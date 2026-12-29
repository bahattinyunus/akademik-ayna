#!/usr/bin/env python3
"""
akademik-ayna kalite ve gizlilik doğrulama aracı (MIT Lisansı).

Harici bağımlılık gerektirmeden (yalnızca Python standart kütüphanesi) şu
kontrolleri gerçekleştirir:
1. Dosya ve klasör adlarında yalnızca ASCII ve boşluksuz adlandırma
2. Markdown ve YAML dosyalarında olası kişisel veri (PII) taraması
3. Markdown göreli bağlantıları ve GitHub uyumlu başlık anchor doğrulaması
4. .github/ altındaki YAML dosyalarının temel yapı kontrolü
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IGNORED_PARTS = {".git", "__pycache__", ".venv", "venv"}

ALLOWED_EMAIL_DOMAINS = {
    "ornek.edu.tr",
    "example.com",
    "example.org",
    "example.net",
    "universite.edu.tr",
}

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+90[\s-]?)?0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)")
TCKN_RE = re.compile(r"(?<!\d)([1-9]\d{10})(?!\d)")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def is_ignored(path: Path) -> bool:
    return any(part in IGNORED_PARTS for part in path.relative_to(ROOT).parts)


def iter_repo_paths() -> list[Path]:
    paths: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_PARTS)
        base = Path(dirpath)
        for d in dirnames:
            paths.append(base / d)
        for fname in sorted(filenames):
            paths.append(base / fname)
    paths.sort()
    return paths


def is_valid_tckn(number: str) -> bool:
    if len(number) != 11 or not number.isdigit() or number[0] == "0":
        return False
    digits = [int(ch) for ch in number]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = sum(digits[0:10]) % 10
    return digits[9] == d10 and digits[10] == d11


def github_slug(heading_text: str) -> str:
    # Inline markdown bağlantı/kod işaretlerini sadeleştir
    text = re.sub(r"`([^`]*)`", r"\1", heading_text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_~]", "", text)
    # Türkçe 'İ' karakteri Python'da 'i\u0307' üretir; birleştirme noktasını temizle
    text = unicodedata.normalize("NFC", text).lower().replace("\u0307", "")
    # GitHub anchor kuralına yakın: harf, rakam, boşluk ve tire koru; noktalama sil
    cleaned: list[str] = []
    for ch in text:
        if ch.isspace() or ch == "-":
            cleaned.append(ch)
        elif ch.isalnum() or ch == "_":
            cleaned.append(ch)
    slug = "".join(cleaned).strip()
    slug = re.sub(r"\s+", "-", slug)
    return slug


def extract_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    fence_marker = ""
    for line in md_text.splitlines():
        m_fence = FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
            continue
        if in_fence:
            continue
        m_head = HEADING_RE.match(line)
        if m_head:
            base = github_slug(m_head.group(2))
            if not base:
                continue
            if base in counts:
                counts[base] += 1
                anchors.add(f"{base}-{counts[base]}")
            else:
                counts[base] = 0
                anchors.add(base)
    return anchors


def strip_code_fences(md_text: str) -> list[tuple[int, str]]:
    result: list[tuple[int, str]] = []
    in_fence = False
    fence_marker = ""
    for idx, line in enumerate(md_text.splitlines(), start=1):
        m_fence = FENCE_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)[0]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
            continue
        if not in_fence:
            result.append((idx, line))
    return result


def check_filenames(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    for p in paths:
        rel = p.relative_to(ROOT).as_posix()
        if any(ord(ch) > 127 for ch in rel):
            errors.append(f"[DOSYA-ADI] ASCII disi karakter: {rel}")
        if " " in rel:
            errors.append(f"[DOSYA-ADI] Bosluk karakteri: {rel}")
    return errors


PII_EXTS = {".md", ".yml", ".yaml", ".json", ".csv", ".txt", ".html", ".js"}
LANDLINE_RE = re.compile(r"(?<!\w)(?:\+90[\s-]?)?\(0?[234]\d{2}\)[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)")
EXT_HTML_REF_RE = re.compile(r"""(?:<script[^>]+src|<link[^>]+href)\s*=\s*["']https?://""", re.IGNORECASE)


def check_pii(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    for p in paths:
        if not p.is_file() or p.suffix.lower() not in PII_EXTS:
            continue
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for match in EMAIL_RE.finditer(line):
                domain = match.group(1).lower()
                if domain not in ALLOWED_EMAIL_DOMAINS:
                    errors.append(f"[PII-EPOSTA] {rel}:{line_no} -> {match.group(0)}")
            for match in PHONE_RE.finditer(line):
                errors.append(f"[PII-TELEFON] {rel}:{line_no} -> {match.group(0)}")
            for match in LANDLINE_RE.finditer(line):
                errors.append(f"[PII-SABIT-TEL] {rel}:{line_no} -> {match.group(0)}")
            for match in TCKN_RE.finditer(line):
                candidate = match.group(1)
                if is_valid_tckn(candidate):
                    errors.append(f"[PII-TCKN] {rel}:{line_no} -> olasi 11 haneli TCKN tespit edildi")
    return errors


def check_json_and_offline_html(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    for p in paths:
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix.lower() == ".json":
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"[JSON-HATA] {rel} -> {exc}")
        if p.suffix.lower() == ".html":
            text = p.read_text(encoding="utf-8")
            if EXT_HTML_REF_RE.search(text):
                errors.append(f"[HTML-HARICI-KAYNAK] {rel} cevrimdisi olmali; harici http(s) script/link bulundu")
    return errors


def check_markdown_links(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    md_files = [p for p in paths if p.is_file() and p.suffix.lower() == ".md"]
    anchor_cache: dict[Path, set[str]] = {}

    for p in md_files:
        text = p.read_text(encoding="utf-8")
        anchor_cache[p.resolve()] = extract_anchors(text)

    for p in md_files:
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        for line_no, line in strip_code_fences(text):
            # Satır içi kod bloklarını temizle
            scan_line = re.sub(r"`[^`]*`", "", line)
            for match in LINK_RE.finditer(scan_line):
                raw_target = match.group(1).strip()
                if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "tel:")):
                    continue
                target_no_title = raw_target.split()[0].strip("<>")
                if "#" in target_no_title:
                    path_part, anchor_part = target_no_title.split("#", 1)
                else:
                    path_part, anchor_part = target_no_title, ""

                if path_part:
                    target_path = (p.parent / path_part).resolve()
                    if not target_path.exists():
                        errors.append(f"[LINK-KIRIK] {rel}:{line_no} -> {raw_target}")
                        continue
                else:
                    target_path = p.resolve()

                if anchor_part and target_path.suffix.lower() == ".md":
                    target_anchors = anchor_cache.get(target_path, set())
                    norm_anchor = unicodedata.normalize("NFC", anchor_part).lower().replace("\u0307", "")
                    if norm_anchor not in target_anchors:
                        errors.append(f"[ANCHOR-KIRIK] {rel}:{line_no} -> {raw_target}")
    return errors


def check_yaml_files(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    try:
        import yaml  # type: ignore
    except ImportError:
        yaml = None

    for p in paths:
        if not p.is_file() or p.suffix.lower() not in {".yml", ".yaml"}:
            continue
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        if not text.strip():
            errors.append(f"[YAML-BOS] {rel}")
            continue
        if "\t" in text:
            errors.append(f"[YAML-SEKME] {rel} icinde tab karakteri bulundu")
        if yaml is not None:
            try:
                parsed = yaml.safe_load(text)
            except Exception as exc:  # pragma: no cover
                errors.append(f"[YAML-HATA] {rel} -> {exc}")
                continue
            if not isinstance(parsed, dict):
                errors.append(f"[YAML-YAPI] {rel} ust duzey sozluk (mapping) olmali")
        else:
            # PyYAML yoksa temel anahtar kontrolü
            if rel.startswith(".github/ISSUE_TEMPLATE/"):
                if "config.yml" in rel:
                    required = ("blank_issues_enabled",)
                else:
                    required = ("name", "body")
            elif rel.startswith(".github/workflows/"):
                required = ("name", "jobs")
            else:
                required = ()
            for key in required:
                if not re.search(rf"(?m)^{re.escape(key)}\s*:", text):
                    errors.append(f"[YAML-EKSIK-ANAHTAR] {rel} -> '{key}:' bulunamadi")
    return errors


def check_utf8_and_images(paths: list[Path]) -> list[str]:
    errors: list[str] = []
    image_exts = {".jpg", ".jpeg", ".png", ".webp", ".svg"}
    for p in paths:
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix.lower() in {".md", ".yml", ".yaml", ".py", ".json", ".csv", ".txt", ".html"}:
            try:
                p.read_bytes().decode("utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"[UTF8-HATA] {rel} -> {exc}")
        if rel.startswith("gorseller/") and p.suffix.lower() in image_exts:
            if p.stat().st_size == 0:
                errors.append(f"[GORSEL-BOS] {rel} (0 bayt)")
    return errors


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    paths = iter_repo_paths()
    all_errors: list[str] = []

    checks = [
        ("Dosya adlari", check_filenames),
        ("UTF-8 ve gorsel dosya kontrolu", check_utf8_and_images),
        ("PII / Gizlilik taramasi", check_pii),
        ("Markdown baglanti ve anchor kontrolu", check_markdown_links),
        ("YAML yapi kontrolu", check_yaml_files),
        ("JSON ve cevrimdisi HTML kontrolu", check_json_and_offline_html),
    ]

    print(f"akademik-ayna dogrulama baslatildi ({ROOT})")
    print("-" * 60)

    for label, fn in checks:
        errs = fn(paths)
        status = "TAMAM" if not errs else f"HATA ({len(errs)})"
        print(f"[{status}] {label}")
        for err in errs:
            print(f"   - {err}")
        all_errors.extend(errs)

    print("-" * 60)
    if all_errors:
        print(f"Toplam {len(all_errors)} hata bulundu.")
        return 1

    print("Tum kontroller basariyla gecti (0 hata).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
