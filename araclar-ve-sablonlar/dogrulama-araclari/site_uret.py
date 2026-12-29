#!/usr/bin/env python3
"""
akademik-ayna statik dokümantasyon sitesi üreticisi (MIT Lisansı).

Copyright (c) 2026 Bahattin Yunus Çetin ve akademik-ayna katkıcıları

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Sıfır bağımlılıkla (yalnızca Python 3.10+ standart kütüphanesi) deponun tüm
Markdown içeriğini aranabilir, çevrimdışı çalışan, çok sayfalı statik web
sitesine (`docs/s/`) dönüştürür.
"""

from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "docs"
SITE_DIR = DOCS_DIR / "s"
IMAGES_SRC_DIR = ROOT / "gorseller"
IMAGES_DST_DIR = DOCS_DIR / "assets" / "gorseller"

REPO_URL = "https://github.com/bahattinyunus/akademik-ayna"
BLOB_BASE = f"{REPO_URL}/blob/main/"

ROOT_FILES: tuple[str, ...] = (
    "README.md",
    "README.en.md",
    "sozluk-ve-sss.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "SUPPORT.md",
)

CONTENT_DIRS: tuple[str, ...] = (
    "kok-neden-analizi",
    "vaka-taksonomisi",
    "hukuki-ve-idari-rehber",
    "cozum-tasarimlari",
    "araclar-ve-sablonlar",
    "arastirmalar",
    "saha-istihbarati",
    "rol-rehberleri",
    "egitim-ve-atolye",
    "uygulama-rehberleri",
    "ornek-vaka-calismalari",
    "hizli-basvuru-kartlari",
    "kaynakca",
    "veri-setleri",
)

IMAGE_EXTS: frozenset[str] = frozenset({".jpg", ".jpeg", ".png", ".svg", ".webp", ".gif"})

CATEGORY_LABELS: dict[str, str] = {
    "_kok": "Genel Bakış ve Başvuru",
    "kok-neden-analizi": "Kök Neden Analizi",
    "vaka-taksonomisi": "Vaka Taksonomisi",
    "hukuki-ve-idari-rehber": "Hukuki ve İdari Rehber",
    "cozum-tasarimlari": "Çözüm Tasarımları",
    "araclar-ve-sablonlar": "Araçlar ve Şablonlar",
    "arastirmalar": "Araştırmalar ve Analizler",
    "saha-istihbarati": "Saha İstihbaratı",
    "rol-rehberleri": "Rol Rehberleri",
    "egitim-ve-atolye": "Eğitim ve Atölye",
    "uygulama-rehberleri": "Uygulama Rehberleri",
    "ornek-vaka-calismalari": "Örnek Vaka Çalışmaları",
    "hizli-basvuru-kartlari": "Hızlı Başvuru Kartları",
    "kaynakca": "Kaynakça",
    "veri-setleri": "Veri Setleri",
}

CATEGORY_ORDER: dict[str, int] = {
    "_kok": 0,
    **{name: idx + 1 for idx, name in enumerate(CONTENT_DIRS)},
}

# Türkçe katlama tablosu (arama normalizasyonu için)
_TR_FOLD_TABLE = str.maketrans(
    {
        "ç": "c",
        "Ç": "c",
        "ğ": "g",
        "Ğ": "g",
        "ı": "i",
        "I": "i",
        "İ": "i",
        "ö": "o",
        "Ö": "o",
        "ş": "s",
        "Ş": "s",
        "ü": "u",
        "Ü": "u",
    }
)

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})([^\n]*)$")
HR_RE = re.compile(r"^ {0,3}(?:(\*\s*){3,}|(-\s*){3,}|(_\s*){3,})$")
UL_ITEM_RE = re.compile(r"^([ \t]*)([-*+])\s+(.*)$")
OL_ITEM_RE = re.compile(r"^([ \t]*)(\d+)[.)]\s+(.*)$")
TASK_RE = re.compile(r"^\[([ xX])\]\s+(.*)$")
BQ_RE = re.compile(r"^ {0,3}>\s?(.*)$")
TABLE_SEP_CELL_RE = re.compile(r"^:?-{2,}:?$")
BR_TAG_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
DETAILS_OPEN_RE = re.compile(r"^ {0,3}<details(?:\s+open)?>\s*$", re.IGNORECASE)
DETAILS_CLOSE_RE = re.compile(r"^ {0,3}</details>\s*$", re.IGNORECASE)
SUMMARY_LINE_RE = re.compile(r"^ {0,3}<summary>(.*?)</summary>\s*$", re.IGNORECASE)

MAX_SEARCH_TEXT_LEN = 3200
MAX_SUMMARY_LEN = 190


@dataclass(frozen=True)
class HeadingEntry:
    level: int
    text: str
    slug: str


@dataclass(frozen=True)
class PageMeta:
    source_rel: str  # örn. "vaka-taksonomisi/ogrenci-akademisyen.md"
    out_rel: str  # örn. "vaka-taksonomisi/ogrenci-akademisyen.html"
    category_key: str
    category_label: str
    title: str
    summary: str
    search_text: str
    reading_minutes: int = 1


def turkish_search_norm(text: str) -> str:
    """Türkçe karakter duyarsız arama normalizasyonu yapar."""
    if not text:
        return ""
    folded = text.translate(_TR_FOLD_TABLE).lower().replace("\u0307", "")
    decomposed = unicodedata.normalize("NFKD", folded)
    ascii_ish = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    cleaned = re.sub(r"[^a-z0-9]+", " ", ascii_ish)
    return cleaned.strip()


def github_slug(heading_text: str) -> str:
    """GitHub uyumlu Türkçe anchor kimliği üretir (kontroller.py ile uyumlu)."""
    text = re.sub(r"`([^`]*)`", r"\1", heading_text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_~]", "", text)
    text = unicodedata.normalize("NFC", text).lower().replace("\u0307", "")
    cleaned: list[str] = []
    for ch in text:
        if ch.isspace() or ch == "-":
            cleaned.append(ch)
        elif ch.isalnum() or ch == "_":
            cleaned.append(ch)
    slug = "".join(cleaned).strip()
    slug = re.sub(r"\s+", "-", slug)
    return slug


def _strip_inline_md(text: str) -> str:
    """Başlık ve özet çıkarımı için satır içi Markdown işaretlerini temizler."""
    text = BR_TAG_RE.sub(" ", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"[*_~]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _md_to_plain_text(md_text: str) -> str:
    """Arama indeksi için Markdown içeriğini sade metne çevirir."""
    lines_out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in md_text.splitlines():
        m_open = FENCE_OPEN_RE.match(line)
        if not in_fence and m_open:
            in_fence = True
            fence_char = m_open.group(1)[0]
            fence_len = len(m_open.group(1))
            continue
        if in_fence:
            stripped = line.lstrip()
            if stripped.startswith(fence_char * fence_len) and stripped.strip() == fence_char * len(stripped.strip()):
                in_fence = False
            continue
        if HR_RE.match(line):
            continue
        cleaned = line.strip()
        if not cleaned:
            continue
        if DETAILS_OPEN_RE.match(line) or DETAILS_CLOSE_RE.match(line):
            continue
        m_sum = SUMMARY_LINE_RE.match(line)
        if m_sum:
            cleaned = m_sum.group(1).strip()
            if not cleaned:
                continue
        # Tablo ayraç satırlarını atla
        if _is_table_separator(cleaned):
            continue
        cleaned = re.sub(r"^#{1,6}\s+", "", cleaned)
        cleaned = re.sub(r"^>\s*", "", cleaned)
        cleaned = re.sub(r"^[-*+]\s+(?:\[[ xX]\]\s+)?", "", cleaned)
        cleaned = re.sub(r"^\d+[.)]\s+", "", cleaned)
        cleaned = cleaned.replace("|", " ")
        cleaned = _strip_inline_md(cleaned)
        if cleaned:
            lines_out.append(cleaned)
    return " ".join(lines_out)


def _extract_summary(md_text: str, title: str) -> str:
    """İlk anlamlı düz yazı paragrafından kısa bir özet çıkarır."""
    in_fence = False
    fence_char = ""
    fence_len = 0
    para_lines: list[str] = []

    def flush() -> str | None:
        if not para_lines:
            return None
        joined = _strip_inline_md(" ".join(para_lines))
        para_lines.clear()
        if not joined or joined.lower() == title.lower():
            return None
        if len(joined) < 25:
            return None
        if len(joined) > MAX_SUMMARY_LEN:
            cut = joined[:MAX_SUMMARY_LEN].rsplit(" ", 1)[0]
            return f"{cut}…"
        return joined

    for line in md_text.splitlines():
        m_open = FENCE_OPEN_RE.match(line)
        if not in_fence and m_open:
            cand = flush()
            if cand:
                return cand
            in_fence = True
            fence_char = m_open.group(1)[0]
            fence_len = len(m_open.group(1))
            continue
        if in_fence:
            stripped = line.lstrip()
            if stripped.startswith(fence_char * fence_len) and stripped.strip() == fence_char * len(stripped.strip()):
                in_fence = False
            continue
        s = line.strip()
        if not s:
            cand = flush()
            if cand:
                return cand
            continue
        if (
            HEADING_RE.match(line)
            or HR_RE.match(line)
            or DETAILS_OPEN_RE.match(line)
            or DETAILS_CLOSE_RE.match(line)
            or SUMMARY_LINE_RE.match(line)
            or s.startswith(("|", ">", "!["))
            or UL_ITEM_RE.match(line)
            or OL_ITEM_RE.match(line)
        ):
            cand = flush()
            if cand:
                return cand
            continue
        # Sadece badge satırlarını atla
        if re.fullmatch(r"(?:\s*\[!\[[^\]]*\]\([^)]+\)\]\([^)]+\)\s*)+", s):
            continue
        para_lines.append(s)

    return flush() or title


def _rel_posix(from_dir: str, to_path: str) -> str:
    """`from_dir` dizininden `to_path` hedefine POSIX göreli yol üretir."""
    base = from_dir or "."
    rel = posixpath.relpath(to_path, base)
    return rel


def _is_table_separator(line: str) -> bool:
    s = line.strip()
    if "-" not in s:
        return False
    cells = _split_table_row(s)
    if not cells:
        return False
    # En az bir ayraç hücresi ve tümü geçerli ayraç biçiminde olmalı
    return all(TABLE_SEP_CELL_RE.match(c.strip()) for c in cells)


def _split_table_row(line: str) -> list[str]:
    """Kaçışlı `\\|` ve satır içi kod içindeki `|` işaretlerini koruyarak böler."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith(r"\|"):
        s = s[:-1]

    cells: list[str] = []
    buf: list[str] = []
    in_code = False
    code_ticks = 0
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n and s[i + 1] == "|":
            buf.append("|")
            i += 2
            continue
        if ch == "`":
            j = i
            while j < n and s[j] == "`":
                j += 1
            tick_len = j - i
            if not in_code:
                in_code = True
                code_ticks = tick_len
            elif tick_len == code_ticks:
                in_code = False
            buf.append(s[i:j])
            i = j
            continue
        if ch == "|" and not in_code:
            cells.append("".join(buf).strip())
            buf.clear()
            i += 1
            continue
        buf.append(ch)
        i += 1
    cells.append("".join(buf).strip())
    return cells


def _parse_table_alignments(sep_line: str) -> list[str]:
    aligns: list[str] = []
    for cell in _split_table_row(sep_line):
        c = cell.strip()
        left = c.startswith(":")
        right = c.endswith(":")
        if left and right:
            aligns.append("center")
        elif right:
            aligns.append("right")
        elif left:
            aligns.append("left")
        else:
            aligns.append("")
    return aligns


def _extract_paren_target(text: str, start_idx: int) -> tuple[str, int] | None:
    """`text[start_idx] == '('` iken dengeli kapanış parantezine kadar hedefi okur."""
    if start_idx >= len(text) or text[start_idx] != "(":
        return None
    depth = 0
    i = start_idx
    while i < len(text):
        ch = text[i]
        if ch == "\\" and i + 1 < len(text):
            i += 2
            continue
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return text[start_idx + 1 : i], i + 1
        i += 1
    return None


def _split_link_target_and_title(raw: str) -> tuple[str, str]:
    s = raw.strip()
    if not s:
        return "", ""
    # İsteğe bağlı başlık: url "başlık" veya url 'başlık'
    m = re.match(r'^(\S+)\s+(?:"([^"]*)"|\'([^\']*)\')$', s)
    if m:
        url = m.group(1).strip("<>")
        title = m.group(2) if m.group(2) is not None else (m.group(3) or "")
        return url, title
    return s.strip("<>"), ""


def resolve_link_target(
    raw_url: str,
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
) -> tuple[str, bool]:
    """
    Markdown göreli bağlantısını statik site (`docs/s/`) hedefine çevirir.

    Dönen değer: `(cozulmus_url, harici_mi)`.
    """
    url = raw_url.strip()
    if not url:
        return "#", False
    if url.startswith(("http://", "https://")):
        return url, True
    if url.startswith(("mailto:", "tel:")):
        return url, False
    if url.startswith("#"):
        anchor = unicodedata.normalize("NFC", url[1:]).lower().replace("\u0307", "")
        return f"#{anchor}", False

    if "#" in url:
        path_part, anchor_part = url.split("#", 1)
        norm_anchor = unicodedata.normalize("NFC", anchor_part).lower().replace("\u0307", "")
        frag = f"#{norm_anchor}" if norm_anchor else ""
    else:
        path_part = url
        frag = ""

    source_dir = posixpath.dirname(source_rel)
    resolved_rel = posixpath.normpath(posixpath.join(source_dir, path_part))
    if resolved_rel.startswith("./"):
        resolved_rel = resolved_rel[2:]

    # Üretilen HTML sayfalarından biri mi?
    if resolved_rel in site_pages:
        target_html = resolved_rel[:-3] + ".html"
        return _rel_posix(source_dir, target_html) + frag, False

    # Kopyalanan görsellerden biri mi?
    if resolved_rel.startswith("gorseller/"):
        img_rel = resolved_rel[len("gorseller/") :]
        if img_rel in copied_images:
            # docs/s/<source_dir> -> docs/assets/gorseller/<img_rel>
            s_dir = f"s/{source_dir}" if source_dir else "s"
            return _rel_posix(s_dir, f"assets/gorseller/{img_rel}"), False

    # Portal araçları doğrudan docs/ altında
    if resolved_rel == "docs/index.html":
        s_dir = f"s/{source_dir}" if source_dir else "s"
        return _rel_posix(s_dir, "index.html") + frag, False
    if resolved_rel == "araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html":
        s_dir = f"s/{source_dir}" if source_dir else "s"
        return _rel_posix(s_dir, "arac.html") + frag, False

    # Diğer depo dosyaları (CONTRIBUTING.md, LICENSE, .py, .csv, .json vb.) -> GitHub blob
    return f"{BLOB_BASE}{resolved_rel}{frag}", True


def _render_image_tag(
    alt: str,
    raw_url: str,
    title: str,
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
) -> str:
    alt_esc = html.escape(alt, quote=True)
    title_attr = f' title="{html.escape(title, quote=True)}"' if title else ""
    url = raw_url.strip()

    # Çevrimdışı politika: uzak badge/görsel <img> üretme
    if url.startswith(("http://", "https://")):
        label = alt_esc or "rozet"
        return f'<span class="md-badge"{title_attr}>{label}</span>'

    resolved, _ = resolve_link_target(url, source_rel, site_pages, copied_images)
    src_esc = html.escape(resolved, quote=True)
    return f'<img src="{src_esc}" alt="{alt_esc}" loading="lazy"{title_attr}>'


def _format_emphasis(text: str) -> str:
    """HTML kaçışlanmış metin üzerinde kalın, italik ve üstü çizili biçimlendirme uygular."""
    # Üçlü kalın+italik
    text = re.sub(r"\*\*\*([^\s*](?:.*?[^\s*])?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"(?<!\w)___([^\s_](?:.*?[^\s_])?)___(?!\w)", r"<strong><em>\1</em></strong>", text)
    # Kalın
    text = re.sub(r"\*\*([^\s*](?:.*?[^\s*])?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)__([^\s_](?:.*?[^\s_])?)__(?!\w)", r"<strong>\1</strong>", text)
    # İtalik (snake_case tanımlayıcılarını bozmamaya dikkat et)
    text = re.sub(r"(?<!\*)\*([^\s*](?:[^*]*?[^\s*])?)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"(?<!\w)_([^\s_](?:[^_]*?[^\s_])?)_(?!\w)", r"<em>\1</em>", text)
    # Üstü çizili
    text = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", text)
    return text


def render_inline(
    text: str,
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
    _tokens: list[str] | None = None,
) -> str:
    """Satır içi Markdown öğelerini güvenli HTML'e dönüştürür."""
    is_root = _tokens is None
    tokens: list[str] = [] if _tokens is None else _tokens

    def stash(fragment: str) -> str:
        idx = len(tokens)
        tokens.append(fragment)
        return f"\x00T{idx}\x00"

    # 1. Satır içi kod bloklarını koru
    def replace_code(match: re.Match[str]) -> str:
        content = match.group(2)
        if content.startswith(" ") and content.endswith(" ") and len(content) > 2:
            content = content[1:-1]
        return stash(f"<code>{html.escape(content)}</code>")

    work = INLINE_CODE_RE.sub(replace_code, text)

    # 2. Güvenli <br> etiketlerini koru
    work = BR_TAG_RE.sub(lambda _: stash("<br>"), work)

    # 3. Görsel ve bağlantıları tek geçişte çözümle (iç içe parantez/köşeli destekli)
    out: list[str] = []
    i = 0
    n = len(work)
    while i < n:
        is_img = work[i] == "!" and i + 1 < n and work[i + 1] == "["
        is_link = work[i] == "["
        if is_img or is_link:
            bracket_start = i + 1 if is_img else i
            depth = 0
            j = bracket_start
            found_close = -1
            while j < n:
                if work[j] == "[":
                    depth += 1
                elif work[j] == "]":
                    depth -= 1
                    if depth == 0:
                        found_close = j
                        break
                j += 1
            if found_close != -1 and found_close + 1 < n and work[found_close + 1] == "(":
                parsed_target = _extract_paren_target(work, found_close + 1)
                if parsed_target is not None:
                    raw_inner, end_pos = parsed_target
                    label_raw = work[bracket_start + 1 : found_close]
                    url_part, title_part = _split_link_target_and_title(raw_inner)
                    if is_img:
                        img_html = _render_image_tag(
                            label_raw,
                            url_part,
                            title_part,
                            source_rel,
                            site_pages,
                            copied_images,
                        )
                        out.append(stash(img_html))
                    else:
                        href, is_ext = resolve_link_target(
                            url_part, source_rel, site_pages, copied_images
                        )
                        inner_html = render_inline(
                            label_raw, source_rel, site_pages, copied_images, _tokens=tokens
                        )
                        # Badge içeriğini doğrudan koru
                        href_esc = html.escape(href, quote=True)
                        title_attr = (
                            f' title="{html.escape(title_part, quote=True)}"'
                            if title_part
                            else ""
                        )
                        ext_attr = (
                            ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
                        )
                        link_html = f'<a href="{href_esc}"{title_attr}{ext_attr}>{inner_html}</a>'
                        out.append(stash(link_html))
                    i = end_pos
                    continue
        out.append(work[i])
        i += 1

    joined = "".join(out)
    # 4. Kaçış + vurgu
    escaped = html.escape(joined, quote=False)
    formatted = _format_emphasis(escaped)

    if not is_root:
        return formatted

    # 5. Korunan token'ları geri yerleştir
    def restore(match: re.Match[str]) -> str:
        return tokens[int(match.group(1))]

    # Token yer tutucularını güvenle geri çöz (iç içe durumlar için döngü)
    prev = None
    result = formatted
    while result != prev:
        prev = result
        result = re.sub(r"\x00T(\d+)\x00", restore, result)
    return result


def _indent_width(indent_str: str) -> int:
    return len(indent_str.expandtabs(4))


def _match_list_line(line: str) -> tuple[str, int, str] | None:
    m_ul = UL_ITEM_RE.match(line)
    if m_ul:
        return "ul", _indent_width(m_ul.group(1)), m_ul.group(3)
    m_ol = OL_ITEM_RE.match(line)
    if m_ol:
        return "ol", _indent_width(m_ol.group(1)), m_ol.group(3)
    return None


def _is_block_start(lines: list[str], idx: int) -> bool:
    line = lines[idx]
    if FENCE_OPEN_RE.match(line):
        return True
    if HEADING_RE.match(line):
        return True
    if HR_RE.match(line):
        return True
    if DETAILS_OPEN_RE.match(line):
        return True
    if BQ_RE.match(line):
        return True
    if _match_list_line(line) is not None:
        return True
    if idx + 1 < len(lines) and "|" in line and _is_table_separator(lines[idx + 1]):
        return True
    return False


def _render_list_block(
    lines: list[str],
    start_idx: int,
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
    headings: list[HeadingEntry],
    slug_counts: dict[str, int],
) -> tuple[str, int]:
    """İç içe sıralı, sırasız ve görev listelerini HTML'e dönüştürür."""
    first = _match_list_line(lines[start_idx])
    assert first is not None
    list_type, base_indent, _ = first

    items_html: list[str] = []
    i = start_idx
    n = len(lines)

    while i < n:
        if not lines[i].strip():
            # Boş satırdan sonra aynı veya daha girintili liste öğesi varsa devam et
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                nxt = _match_list_line(lines[j])
                if nxt is not None and nxt[1] >= base_indent:
                    if nxt[1] == base_indent and nxt[0] != list_type:
                        break
                    i = j
                    continue
            break

        matched = _match_list_line(lines[i])
        if matched is None:
            break
        cur_type, cur_indent, cur_text = matched
        if cur_indent < base_indent:
            break
        if cur_indent == base_indent and cur_type != list_type:
            break
        if cur_indent > base_indent:
            # Beklenmeyen üst girinti
            break

        # Görev listesi mi?
        task_match = TASK_RE.match(cur_text)
        li_class = ""
        item_prefix = ""
        item_body_first = cur_text
        if task_match:
            checked = task_match.group(1).lower() == "x"
            li_class = ' class="task-item"'
            chk_attr = " checked" if checked else ""
            item_prefix = f'<input type="checkbox" disabled{chk_attr} aria-label="Görev durumu"> '
            item_body_first = task_match.group(2)

        content_parts: list[str] = [
            item_prefix + render_inline(item_body_first, source_rel, site_pages, copied_images)
        ]
        i += 1

        # Alt öğeleri ve devam satırlarını topla
        sub_lines: list[str] = []
        while i < n:
            ln = lines[i]
            if not ln.strip():
                # Bir sonraki dolu satır hala bu öğeye ait mi?
                j = i + 1
                while j < n and not lines[j].strip():
                    j += 1
                if j < n:
                    nxt_list = _match_list_line(lines[j])
                    nxt_indent = _indent_width(re.match(r"^[ \t]*", lines[j]).group(0))  # type: ignore[union-attr]
                    if nxt_list is not None and nxt_list[1] > base_indent:
                        sub_lines.append("")
                        i += 1
                        continue
                    if nxt_list is None and nxt_indent > base_indent:
                        sub_lines.append("")
                        i += 1
                        continue
                break

            nxt_list = _match_list_line(ln)
            if nxt_list is not None:
                if nxt_list[1] > base_indent:
                    sub_lines.append(ln)
                    i += 1
                    continue
                break

            # Kod bloğu bu öğeye gömülü mü?
            lead_ws = re.match(r"^[ \t]*", ln).group(0)  # type: ignore[union-attr]
            lead_indent = _indent_width(lead_ws)
            if lead_indent > base_indent:
                sub_lines.append(ln)
                i += 1
                continue
            break

        if sub_lines:
            # Ortak minimum girintiyi kırp (alt blokları temiz ayrıştırmak için)
            non_empty = [s for s in sub_lines if s.strip()]
            min_ind = min(
                (_indent_width(re.match(r"^[ \t]*", s).group(0)) for s in non_empty),  # type: ignore[union-attr]
                default=0,
            )
            dedented: list[str] = []
            for s in sub_lines:
                if not s.strip():
                    dedented.append("")
                    continue
                expanded = s.expandtabs(4)
                dedented.append(expanded[min_ind:] if len(expanded) >= min_ind else expanded.lstrip())

            sub_html = _render_blocks(
                dedented,
                source_rel,
                site_pages,
                copied_images,
                headings,
                slug_counts,
                record_headings=False,
            )
            # Tek paragraflı sade devam satırlarını <br> veya alt blok olarak ekle
            if sub_html:
                content_parts.append("\n" + sub_html)

        items_html.append(f"<li{li_class}>{''.join(content_parts)}</li>")

    tag = list_type
    cls_attr = ' class="contains-task-list"' if any('task-item' in it for it in items_html) else ""
    return f"<{tag}{cls_attr}>\n" + "\n".join(items_html) + f"\n</{tag}>", i


def _render_blocks(
    lines: list[str],
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
    headings: list[HeadingEntry],
    slug_counts: dict[str, int],
    *,
    record_headings: bool = True,
) -> str:
    blocks: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue

        # 1. Fenced code block (Mermaid dahil)
        m_fence = FENCE_OPEN_RE.match(line)
        if m_fence:
            marker = m_fence.group(1)
            fence_char = marker[0]
            fence_len = len(marker)
            lang = m_fence.group(2).strip().split()[0].lower() if m_fence.group(2).strip() else ""
            code_lines: list[str] = []
            i += 1
            while i < n:
                cur = lines[i]
                stripped = cur.lstrip()
                if (
                    stripped.startswith(fence_char * fence_len)
                    and stripped.strip() == fence_char * len(stripped.strip())
                ):
                    i += 1
                    break
                code_lines.append(cur)
                i += 1
            code_escaped = html.escape("\n".join(code_lines))
            if lang == "mermaid":
                blocks.append(
                    '<figure class="mermaid-block">'
                    '<figcaption class="mermaid-note">'
                    "Diyagram kaynağı (Mermaid) — çevrimdışı sürümde harici JavaScript "
                    "yüklenmediği için kaynak biçiminde gösterilmektedir."
                    "</figcaption>"
                    f'<pre class="mermaid-kaynak"><code>{code_escaped}</code></pre>'
                    "</figure>"
                )
            else:
                lang_attr = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
                data_lang = f' data-lang="{html.escape(lang, quote=True)}"' if lang else ""
                blocks.append(
                    f'<pre class="code-block"{data_lang}><code{lang_attr}>{code_escaped}</code></pre>'
                )
            continue

        # 1b. Güvenli <details> / <summary> bloğu
        if DETAILS_OPEN_RE.match(line):
            is_open = bool(re.search(r"\bopen\b", line, re.IGNORECASE))
            depth = 1
            j = i + 1
            inner_in_fence = False
            inner_fence_char = ""
            inner_fence_len = 0
            found_close = -1
            while j < n:
                cur_line = lines[j]
                m_inner_open = FENCE_OPEN_RE.match(cur_line)
                if not inner_in_fence and m_inner_open:
                    inner_in_fence = True
                    inner_fence_char = m_inner_open.group(1)[0]
                    inner_fence_len = len(m_inner_open.group(1))
                    j += 1
                    continue
                if inner_in_fence:
                    stripped = cur_line.lstrip()
                    if stripped.startswith(inner_fence_char * inner_fence_len) and stripped.strip() == inner_fence_char * len(stripped.strip()):
                        inner_in_fence = False
                    j += 1
                    continue
                if DETAILS_OPEN_RE.match(cur_line):
                    depth += 1
                elif DETAILS_CLOSE_RE.match(cur_line):
                    depth -= 1
                    if depth == 0:
                        found_close = j
                        break
                j += 1
            if found_close != -1:
                inner_lines = lines[i + 1 : found_close]
                summary_html = "Ayrıntılar"
                body_start = 0
                while body_start < len(inner_lines) and not inner_lines[body_start].strip():
                    body_start += 1
                if body_start < len(inner_lines):
                    m_sum = SUMMARY_LINE_RE.match(inner_lines[body_start])
                    if m_sum:
                        summary_html = render_inline(
                            m_sum.group(1).strip(), source_rel, site_pages, copied_images
                        )
                        body_start += 1
                body_lines = inner_lines[body_start:]
                inner_html = _render_blocks(
                    body_lines,
                    source_rel,
                    site_pages,
                    copied_images,
                    headings,
                    slug_counts,
                    record_headings=False,
                )
                open_attr = " open" if is_open else ""
                blocks.append(
                    f'<details class="md-details"{open_attr}>\n'
                    f"<summary>{summary_html}</summary>\n"
                    f'<div class="md-details-body">\n{inner_html}\n</div>\n'
                    "</details>"
                )
                i = found_close + 1
                continue
            blocks.append(f"<p>{render_inline(line.strip(), source_rel, site_pages, copied_images)}</p>")
            i += 1
            continue

        # 2. Başlıklar (h1-h6) + GitHub uyumlu Türkçe anchor
        m_head = HEADING_RE.match(line)
        if m_head:
            level = len(m_head.group(1))
            raw_heading = m_head.group(2).strip()
            base_slug = github_slug(raw_heading)
            slug = ""
            if base_slug:
                if base_slug in slug_counts:
                    slug_counts[base_slug] += 1
                    slug = f"{base_slug}-{slug_counts[base_slug]}"
                else:
                    slug_counts[base_slug] = 0
                    slug = base_slug
            inner_html = render_inline(raw_heading, source_rel, site_pages, copied_images)
            plain_heading = _strip_inline_md(raw_heading)
            if record_headings and slug:
                headings.append(HeadingEntry(level=level, text=plain_heading, slug=slug))
            id_attr = f' id="{html.escape(slug, quote=True)}"' if slug else ""
            anchor_link = (
                f' <a class="heading-anchor" href="#{html.escape(slug, quote=True)}" '
                f'aria-label="Bu başlığa bağlantı">#</a>'
                if slug
                else ""
            )
            blocks.append(f"<h{level}{id_attr}>{inner_html}{anchor_link}</h{level}>")
            i += 1
            continue

        # 3. Yatay ayraç
        if HR_RE.match(line):
            blocks.append("<hr>")
            i += 1
            continue

        # 4. Tablo
        if i + 1 < n and "|" in line and _is_table_separator(lines[i + 1]):
            headers = _split_table_row(line)
            aligns = _parse_table_alignments(lines[i + 1])
            col_count = max(len(headers), len(aligns))
            thead_cells: list[str] = []
            for c_idx in range(col_count):
                cell_raw = headers[c_idx] if c_idx < len(headers) else ""
                align = aligns[c_idx] if c_idx < len(aligns) else ""
                style_attr = f' style="text-align:{align}"' if align else ""
                cell_html = render_inline(cell_raw, source_rel, site_pages, copied_images)
                thead_cells.append(f"<th{style_attr}>{cell_html}</th>")
            i += 2
            tbody_rows: list[str] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                row_cells_raw = _split_table_row(lines[i])
                row_cells: list[str] = []
                for c_idx in range(col_count):
                    cell_raw = row_cells_raw[c_idx] if c_idx < len(row_cells_raw) else ""
                    align = aligns[c_idx] if c_idx < len(aligns) else ""
                    style_attr = f' style="text-align:{align}"' if align else ""
                    cell_html = render_inline(cell_raw, source_rel, site_pages, copied_images)
                    row_cells.append(f"<td{style_attr}>{cell_html}</td>")
                tbody_rows.append("<tr>" + "".join(row_cells) + "</tr>")
                i += 1
            tbody_html = "\n".join(tbody_rows)
            blocks.append(
                '<div class="table-wrap"><table>\n'
                f"<thead><tr>{''.join(thead_cells)}</tr></thead>\n"
                f"<tbody>\n{tbody_html}\n</tbody>\n"
                "</table></div>"
            )
            continue

        # 5. Blockquote
        if BQ_RE.match(line):
            bq_lines: list[str] = []
            while i < n:
                m_bq = BQ_RE.match(lines[i])
                if m_bq:
                    bq_lines.append(m_bq.group(1))
                    i += 1
                else:
                    break
            inner_bq = _render_blocks(
                bq_lines,
                source_rel,
                site_pages,
                copied_images,
                headings,
                slug_counts,
                record_headings=False,
            )
            blocks.append(f"<blockquote>\n{inner_bq}\n</blockquote>")
            continue

        # 6. Sıralı / sırasız / görev / iç içe listeler
        if _match_list_line(line) is not None:
            list_html, next_i = _render_list_block(
                lines,
                i,
                source_rel,
                site_pages,
                copied_images,
                headings,
                slug_counts,
            )
            blocks.append(list_html)
            i = next_i
            continue

        # 7. Paragraf
        para_lines: list[str] = []
        while i < n and lines[i].strip() and not _is_block_start(lines, i):
            para_lines.append(lines[i])
            i += 1
        rendered_lines: list[str] = []
        for idx, pl in enumerate(para_lines):
            hard_break = pl.endswith("  ")
            pl_clean = pl.strip()
            part = render_inline(pl_clean, source_rel, site_pages, copied_images)
            if idx < len(para_lines) - 1:
                rendered_lines.append(part + ("<br>" if hard_break else " "))
            else:
                rendered_lines.append(part)
        para_html = "".join(rendered_lines)
        # Sadece görsel içeren paragrafı sade figure olarak sarmala
        if re.fullmatch(r'<img\s[^>]+>', para_html.strip()):
            blocks.append(f'<figure class="content-figure">{para_html}</figure>')
        else:
            blocks.append(f"<p>{para_html}</p>")

    return "\n\n".join(blocks)


def render_markdown(
    md_text: str,
    source_rel: str,
    site_pages: set[str],
    copied_images: set[str],
) -> tuple[str, list[HeadingEntry], str]:
    """
    Markdown metnini HTML parçasına dönüştürür.

    Dönen değer: `(html_govdesi, basliklar, sayfa_basligi)`.
    """
    headings: list[HeadingEntry] = []
    slug_counts: dict[str, int] = {}
    body_html = _render_blocks(
        md_text.splitlines(),
        source_rel,
        site_pages,
        copied_images,
        headings,
        slug_counts,
        record_headings=True,
    )
    title = ""
    for h in headings:
        if h.level == 1:
            title = h.text
            break
    if not title and headings:
        title = headings[0].text
    if not title:
        title = Path(source_rel).stem.replace("-", " ").title()
    return body_html, headings, title


def _common_css() -> str:
    return """
:root {
  --navy: #0F172A;
  --navy-soft: #1E293B;
  --navy-muted: #334155;
  --teal: #0D9488;
  --teal-dark: #0F766E;
  --teal-soft: #CCFBF1;
  --teal-tint: #F0FDFA;
  --ivory: #F8FAFC;
  --surface: #FFFFFF;
  --surface-alt: #F1F5F9;
  --border: #CBD5E1;
  --border-soft: #E2E8F0;
  --amber: #D97706;
  --amber-soft: #FEF3C7;
  --amber-tint: #FFFBEB;
  --text: #0F172A;
  --text-secondary: #334155;
  --text-muted: #475569;
  --code-bg: #0F172A;
  --code-fg: #E2E8F0;
  --radius: 12px;
  --radius-sm: 8px;
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.06);
  --shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
}

[data-theme="dark"] {
  --ivory: #0B1220;
  --surface: #111A2E;
  --surface-alt: #182338;
  --border: #2C3B57;
  --border-soft: #22304A;
  --teal-soft: #134E4A;
  --teal-tint: #0E2F31;
  --teal-dark: #2DD4BF;
  --amber-soft: #452907;
  --amber-tint: #291B07;
  --text: #F1F5F9;
  --text-secondary: #CBD5E1;
  --text-muted: #94A3B8;
  --code-bg: #070C17;
  --code-fg: #E2E8F0;
  --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.35);
  --shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --ivory: #0B1220;
    --surface: #111A2E;
    --surface-alt: #182338;
    --border: #2C3B57;
    --border-soft: #22304A;
    --teal-soft: #134E4A;
    --teal-tint: #0E2F31;
    --teal-dark: #2DD4BF;
    --amber-soft: #452907;
    --amber-tint: #291B07;
    --text: #F1F5F9;
    --text-secondary: #CBD5E1;
    --text-muted: #94A3B8;
    --code-bg: #070C17;
    --code-fg: #E2E8F0;
    --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.35);
    --shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
  }
}

*, *::before, *::after {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
  scroll-padding-top: 84px;
}

body {
  margin: 0;
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.68;
  color: var(--text);
  background: var(--ivory);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

a {
  color: var(--teal-dark);
  text-decoration-thickness: 1px;
  text-underline-offset: 2px;
}

a:hover {
  color: var(--amber);
}

:focus-visible {
  outline: 3px solid var(--amber);
  outline-offset: 2px;
}

.skip-link {
  position: absolute;
  left: -9999px;
  top: 0;
  background: var(--navy);
  color: #FFFFFF;
  padding: 10px 18px;
  z-index: 1000;
  font-weight: 700;
  border-radius: 0 0 var(--radius-sm) 0;
  text-decoration: none;
}

.skip-link:focus {
  left: 0;
}

/* Üst gezinti çubuğu */
.topbar {
  position: sticky;
  top: 0;
  z-index: 90;
  background: #0F172A;
  border-bottom: 1px solid rgba(148, 163, 184, 0.22);
  color: #F8FAFC;
}

.topbar-inner {
  max-width: 1280px;
  margin: 0 auto;
  padding: 10px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: #F8FAFC;
  text-decoration: none;
  font-weight: 800;
  font-size: 1.05rem;
  letter-spacing: -0.02em;
}

.brand:hover {
  color: #99F6E4;
}

.brand-mark {
  display: inline-grid;
  place-items: center;
  width: 28px;
  height: 28px;
  border-radius: 7px;
  background: linear-gradient(135deg, #0D9488 0%, #0F766E 100%);
  color: #FFFFFF;
  font-size: 0.85rem;
  font-weight: 900;
}

.topnav {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.topnav a {
  color: #E2E8F0;
  text-decoration: none;
  font-size: 0.88rem;
  font-weight: 600;
  padding: 6px 11px;
  border-radius: var(--radius-sm);
  transition: background-color 0.15s ease, color 0.15s ease;
}

.topnav a:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #FFFFFF;
}

.topnav a.active {
  background: #0D9488;
  color: #FFFFFF;
}

/* Ana içerik ızgarası */
.page-shell {
  width: 100%;
  max-width: 1280px;
  margin: 0 auto;
  padding: 24px 20px 56px;
  flex: 1;
}

.breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  font-size: 0.84rem;
  color: var(--text-muted);
  margin-bottom: 18px;
}

.breadcrumb a {
  color: var(--teal-dark);
  text-decoration: none;
  font-weight: 600;
}

.breadcrumb a:hover {
  text-decoration: underline;
}

.doc-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 268px;
  gap: 28px;
  align-items: start;
}

.doc-card {
  background: var(--surface);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius);
  padding: 32px 38px;
  box-shadow: var(--shadow-sm);
  min-width: 0;
}

.doc-meta-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}

.cat-pill {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--teal-dark);
  background: var(--teal-tint);
  border: 1px solid var(--teal-soft);
  padding: 3px 10px;
  border-radius: 999px;
}

.source-pill {
  display: inline-block;
  font-family: var(--font-mono);
  font-size: 0.76rem;
  color: var(--text-muted);
  background: var(--surface-alt);
  border: 1px solid var(--border-soft);
  padding: 3px 9px;
  border-radius: 999px;
}

/* Mobil içindekiler */
.toc-mobile {
  display: none;
  background: var(--surface-alt);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-sm);
  padding: 10px 14px;
  margin-bottom: 20px;
}

.toc-mobile summary {
  cursor: pointer;
  font-weight: 700;
  font-size: 0.9rem;
  color: var(--text);
}

/* Masaüstü içindekiler */
.toc-sidebar {
  position: sticky;
  top: 84px;
  max-height: calc(100vh - 108px);
  overflow-y: auto;
  background: var(--surface);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius);
  padding: 18px 16px;
  box-shadow: var(--shadow-sm);
}

.toc-title {
  margin: 0 0 10px;
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
  font-weight: 800;
}

.toc-list {
  list-style: none;
  margin: 0;
  padding: 0;
}

.toc-list li {
  margin: 0;
}

.toc-list a {
  display: block;
  padding: 4px 8px;
  border-left: 2px solid transparent;
  font-size: 0.85rem;
  line-height: 1.4;
  color: var(--text-secondary);
  text-decoration: none;
  border-radius: 0 6px 6px 0;
}

.toc-list a:hover {
  color: var(--teal-dark);
  background: var(--teal-tint);
  border-left-color: var(--teal);
}

.toc-list .toc-h3 a {
  padding-left: 20px;
  font-size: 0.81rem;
  color: var(--text-muted);
}

/* Markdown tipografisi */
.prose h1, .prose h2, .prose h3, .prose h4, .prose h5, .prose h6 {
  color: var(--text);
  line-height: 1.3;
  letter-spacing: -0.015em;
  margin-top: 1.7em;
  margin-bottom: 0.55em;
  font-weight: 800;
}

.prose > h1:first-child {
  margin-top: 0;
  font-size: 1.95rem;
  padding-bottom: 0.4em;
  border-bottom: 2px solid var(--border-soft);
}

.prose h2 {
  font-size: 1.42rem;
  padding-bottom: 0.25em;
  border-bottom: 1px solid var(--border-soft);
}

.prose h3 { font-size: 1.16rem; }
.prose h4 { font-size: 1.02rem; }

.heading-anchor {
  color: var(--text-muted);
  opacity: 0;
  font-weight: 500;
  font-size: 0.85em;
  text-decoration: none;
  margin-left: 6px;
  transition: opacity 0.15s ease;
}

.prose h1:hover .heading-anchor,
.prose h2:hover .heading-anchor,
.prose h3:hover .heading-anchor,
.prose h4:hover .heading-anchor,
.heading-anchor:focus {
  opacity: 0.85;
}

.prose p {
  margin: 0.85em 0;
}

.prose ul, .prose ol {
  margin: 0.7em 0 0.9em;
  padding-left: 1.6em;
}

.prose li {
  margin: 0.35em 0;
}

.prose li.task-item {
  list-style: none;
  margin-left: -1.35em;
}

.prose li.task-item input[type="checkbox"] {
  accent-color: var(--teal);
  margin-right: 0.45em;
  transform: translateY(1px);
}

.prose hr {
  border: 0;
  border-top: 1px solid var(--border-soft);
  margin: 1.8em 0;
}

.prose blockquote {
  margin: 1.1em 0;
  padding: 12px 18px;
  border-left: 4px solid var(--teal);
  background: var(--teal-tint);
  border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
  color: var(--text-secondary);
}

.prose blockquote > :first-child { margin-top: 0; }
.prose blockquote > :last-child { margin-bottom: 0; }

.prose details.md-details {
  margin: 1.1em 0;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: var(--surface);
  overflow: hidden;
}

.prose details.md-details > summary {
  cursor: pointer;
  padding: 11px 16px;
  font-weight: 700;
  color: var(--text);
  background: var(--surface-alt);
  list-style: none;
  display: flex;
  align-items: center;
  gap: 8px;
}

.prose details.md-details > summary::-webkit-details-marker {
  display: none;
}

.prose details.md-details > summary::before {
  content: "▸";
  color: var(--teal-dark);
  font-size: 0.9em;
  transition: transform 0.15s ease;
}

.prose details.md-details[open] > summary::before {
  transform: rotate(90deg);
}

.prose details.md-details[open] > summary {
  border-bottom: 1px solid var(--border-soft);
}

.prose details.md-details > summary:focus-visible {
  outline: 2px solid var(--teal);
  outline-offset: -2px;
}

.prose .md-details-body {
  padding: 14px 16px;
}

.prose .md-details-body > :first-child { margin-top: 0; }
.prose .md-details-body > :last-child { margin-bottom: 0; }

.prose code {
  font-family: var(--font-mono);
  font-size: 0.88em;
  background: var(--surface-alt);
  border: 1px solid var(--border-soft);
  padding: 1px 5px;
  border-radius: 5px;
}

.prose pre.code-block {
  margin: 1.1em 0;
  padding: 16px 18px;
  background: var(--code-bg);
  color: var(--code-fg);
  border-radius: var(--radius-sm);
  overflow-x: auto;
  line-height: 1.5;
  font-size: 0.86rem;
  border: 1px solid rgba(148, 163, 184, 0.18);
}

.prose pre.code-block code {
  background: transparent;
  border: 0;
  padding: 0;
  color: inherit;
  font-size: inherit;
}

.mermaid-block {
  margin: 1.2em 0;
  border: 1px solid var(--amber);
  background: var(--amber-tint);
  border-radius: var(--radius-sm);
  overflow: hidden;
}

.mermaid-note {
  padding: 8px 14px;
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--amber);
  background: var(--amber-soft);
  border-bottom: 1px solid rgba(217, 119, 6, 0.25);
}

.mermaid-kaynak {
  margin: 0;
  padding: 14px 16px;
  background: var(--surface-alt);
  color: var(--text);
  overflow-x: auto;
  font-family: var(--font-mono);
  font-size: 0.83rem;
  line-height: 1.5;
}

.mermaid-kaynak code {
  background: transparent;
  border: 0;
  padding: 0;
}

.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 1.1em 0;
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-sm);
}

.prose table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.91rem;
  line-height: 1.48;
}

.prose th, .prose td {
  padding: 9px 12px;
  border-bottom: 1px solid var(--border-soft);
  vertical-align: top;
  text-align: left;
}

.prose thead th {
  background: var(--surface-alt);
  color: var(--text);
  font-weight: 700;
  border-bottom: 2px solid var(--border);
}

.prose tbody tr:last-child td {
  border-bottom: 0;
}

.prose tbody tr:hover {
  background: rgba(13, 148, 136, 0.04);
}

.prose img {
  max-width: 100%;
  height: auto;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-soft);
}

.content-figure {
  margin: 1.3em 0;
  text-align: center;
}

.md-badge {
  display: inline-block;
  margin: 2px 3px 2px 0;
  padding: 3px 9px;
  font-size: 0.76rem;
  font-weight: 700;
  border-radius: 999px;
  background: var(--teal-tint);
  color: var(--teal-dark);
  border: 1px solid var(--teal-soft);
  text-decoration: none;
}

/* Önceki / Sonraki */
.pager {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin-top: 24px;
}

.pager a {
  display: block;
  background: var(--surface);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-sm);
  padding: 14px 16px;
  text-decoration: none;
  color: var(--text);
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, transform 0.15s ease;
}

.pager a:hover {
  border-color: var(--teal);
  transform: translateY(-1px);
}

.pager-dir {
  display: block;
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-muted);
  margin-bottom: 3px;
}

.pager-title {
  font-weight: 700;
  font-size: 0.94rem;
  color: var(--teal-dark);
}

.pager-next {
  text-align: right;
}

/* İndeks sayfası */
.index-hero {
  background: linear-gradient(135deg, #0F172A 0%, #1E293B 60%, #0F766E 100%);
  color: #F8FAFC;
  border-radius: var(--radius);
  padding: 30px 32px;
  margin-bottom: 24px;
  box-shadow: var(--shadow);
}

.index-hero h1 {
  margin: 0 0 8px;
  font-size: 1.9rem;
  line-height: 1.2;
}

.index-hero p {
  margin: 0 0 18px;
  color: #CBD5E1;
  max-width: 72ch;
}

.stats-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.stat-chip {
  background: rgba(255, 255, 255, 0.11);
  border: 1px solid rgba(255, 255, 255, 0.18);
  border-radius: 999px;
  padding: 5px 13px;
  font-size: 0.84rem;
  font-weight: 700;
  color: #F8FAFC;
}

.search-panel {
  background: var(--surface);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius);
  padding: 20px 22px;
  margin-bottom: 24px;
  box-shadow: var(--shadow-sm);
}

.search-label {
  display: block;
  font-weight: 800;
  font-size: 0.95rem;
  margin-bottom: 8px;
}

.search-row {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.search-input {
  flex: 1 1 280px;
  padding: 11px 14px;
  font-size: 1rem;
  font-family: var(--font-sans);
  color: var(--text);
  background: var(--ivory);
  border: 2px solid var(--border);
  border-radius: var(--radius-sm);
}

.search-input:focus {
  outline: none;
  border-color: var(--teal);
  box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.18);
}

.search-clear {
  padding: 10px 16px;
  font-size: 0.9rem;
  font-weight: 700;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: var(--surface-alt);
  color: var(--text);
  cursor: pointer;
}

.search-clear:hover {
  border-color: var(--teal);
}

.filter-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-top: 12px;
}

.filter-chip {
  padding: 5px 11px;
  font-size: 0.8rem;
  font-weight: 700;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: var(--surface-alt);
  color: var(--text-secondary);
  cursor: pointer;
}

.filter-chip.active {
  background: var(--teal);
  border-color: var(--teal);
  color: #FFFFFF;
}

.search-status {
  margin: 12px 0 0;
  font-size: 0.86rem;
  color: var(--text-muted);
  font-weight: 600;
}

.results-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 14px;
  margin-bottom: 24px;
}

.cat-section {
  margin-bottom: 28px;
}

.cat-section h2 {
  margin: 0 0 12px;
  font-size: 1.24rem;
  display: flex;
  align-items: center;
  gap: 10px;
  border-bottom: 2px solid var(--border-soft);
  padding-bottom: 6px;
}

.cat-count {
  font-size: 0.78rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  background: var(--surface-alt);
  color: var(--text-muted);
}

.doc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 14px;
}

.doc-tile {
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: var(--surface);
  border: 1px solid var(--border-soft);
  border-radius: var(--radius-sm);
  padding: 16px 18px;
  text-decoration: none;
  color: var(--text);
  box-shadow: var(--shadow-sm);
  transition: border-color 0.15s ease, transform 0.15s ease;
}

.doc-tile:hover {
  border-color: var(--teal);
  transform: translateY(-2px);
}

.doc-tile-cat {
  font-size: 0.74rem;
  font-weight: 700;
  color: var(--teal-dark);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.doc-tile-title {
  font-size: 1rem;
  font-weight: 800;
  color: var(--text);
  line-height: 1.32;
}

.doc-tile-summary {
  font-size: 0.86rem;
  color: var(--text-muted);
  line-height: 1.48;
  margin: 0;
}

.doc-tile-path {
  margin-top: auto;
  padding-top: 6px;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  color: var(--text-muted);
}

.site-footer {
  border-top: 1px solid var(--border-soft);
  background: var(--surface);
  padding: 18px 20px;
  font-size: 0.84rem;
  color: var(--text-muted);
}

.site-footer-inner {
  max-width: 1280px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}

@media (max-width: 960px) {
  .doc-layout {
    grid-template-columns: 1fr;
  }
  .toc-sidebar {
    display: none;
  }
  .toc-mobile {
    display: block;
  }
  .doc-card {
    padding: 22px 18px;
  }
  .pager {
    grid-template-columns: 1fr;
  }
  .pager-next {
    text-align: left;
  }
}

.theme-btn {
  appearance: none;
  border: 1px solid rgba(148, 163, 184, 0.35);
  background: rgba(255, 255, 255, 0.08);
  color: #F8FAFC;
  border-radius: 999px;
  padding: 5px 11px;
  font-size: 0.8rem;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
}

.theme-btn:hover {
  background: rgba(255, 255, 255, 0.16);
}

@media print {
  .topbar, .toc-sidebar, .toc-mobile, .pager, .breadcrumb, .search-panel, .site-footer, .theme-btn {
    display: none !important;
  }
  body {
    background: #FFFFFF !important;
    color: #000000 !important;
    font-size: 11pt;
  }
  .page-shell {
    max-width: none;
    padding: 0;
  }
  .doc-layout {
    display: block;
  }
  .doc-card {
    border: 0;
    box-shadow: none;
    padding: 0;
  }
  .prose a {
    color: #000000;
    text-decoration: underline;
  }
  .prose pre, .mermaid-block, .table-wrap, .prose blockquote, .content-figure {
    break-inside: avoid;
  }
}
""".strip()


_THEME_HEAD_JS = (
    '<script>(function(){try{'
    'var s=localStorage.getItem("akademik-ayna-theme");'
    'var d=window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches;'
    'var t=(s==="dark"||s==="light")?s:(d?"dark":"light");'
    'document.documentElement.setAttribute("data-theme",t);'
    '}catch(_e){}})();</script>'
)

_THEME_BODY_JS = (
    '<script>(function(){'
    'var b=document.getElementById("theme-toggle");'
    'if(!b)return;'
    'function sync(){'
    'var t=document.documentElement.getAttribute("data-theme")==="dark"?"dark":"light";'
    'b.setAttribute("aria-pressed",t==="dark"?"true":"false");'
    'b.setAttribute("aria-label",t==="dark"?"Açık temaya geç":"Koyu temaya geç");'
    'b.textContent=t==="dark"?"☀ Açık":"☾ Koyu";'
    '}'
    'sync();'
    'b.addEventListener("click",function(){'
    'var cur=document.documentElement.getAttribute("data-theme")==="dark"?"dark":"light";'
    'var next=cur==="dark"?"light":"dark";'
    'document.documentElement.setAttribute("data-theme",next);'
    'try{localStorage.setItem("akademik-ayna-theme",next);}catch(_e){}'
    'sync();'
    '});'
    '})();</script>'
)


def _render_topbar(current_s_dir: str, active: str) -> str:
    """`docs/s/<current_s_dir>` konumundan üst gezinti çubuğunu üretir."""
    s_loc = f"s/{current_s_dir}" if current_s_dir else "s"
    portal_href = _rel_posix(s_loc, "index.html")
    docs_href = _rel_posix(s_loc, "s/index.html")
    gozlemevi_href = _rel_posix(s_loc, "veri-gozlemevi.html")
    arac_href = _rel_posix(s_loc, "arac.html")
    dilekce_href = _rel_posix(s_loc, "dilekce-araci.html")
    iklim_href = _rel_posix(s_loc, "iklim-analiz.html")
    sure_href = _rel_posix(s_loc, "sure-hesaplayici.html")
    karar_href = _rel_posix(s_loc, "karar-agaci.html")
    quiz_href = _rel_posix(s_loc, "quiz.html")

    def cls(name: str) -> str:
        return ' class="active"' if active == name else ""

    return (
        '<header class="topbar">'
        '<div class="topbar-inner">'
        f'<a class="brand" href="{html.escape(portal_href, quote=True)}">'
        '<span class="brand-mark" aria-hidden="true">AA</span>'
        "<span>akademik-ayna</span>"
        "</a>"
        '<nav class="topnav" aria-label="Ana gezinti">'
        f'<a href="{html.escape(portal_href, quote=True)}"{cls("portal")}>Portal</a>'
        f'<a href="{html.escape(docs_href, quote=True)}"{cls("docs")}>Dokümanlar</a>'
        f'<a href="{html.escape(gozlemevi_href, quote=True)}">Veri Gözlemevi</a>'
        f'<a href="{html.escape(_rel_posix(s_loc, "protokol-studyosu.html"), quote=True)}">Protokoller</a>'
        f'<a href="{html.escape(_rel_posix(s_loc, "kurum-kiyas.html"), quote=True)}">Kurum Kıyas</a>'
        f'<a href="{html.escape(arac_href, quote=True)}"{cls("arac")}>Olay Günlüğü</a>'
        f'<a href="{html.escape(_rel_posix(s_loc, "dosya-denetleyici.html"), quote=True)}">Dosya Denetleyici</a>'
        f'<a href="{html.escape(dilekce_href, quote=True)}">Dilekçe Stüdyosu</a>'
        f'<a href="{html.escape(iklim_href, quote=True)}">İklim Lab</a>'
        f'<a href="{html.escape(sure_href, quote=True)}">Süre Hesaplayıcı</a>'
        f'<a href="{html.escape(karar_href, quote=True)}"{cls("karar")}>Karar Ağacı</a>'
        f'<a href="{html.escape(quiz_href, quote=True)}"{cls("quiz")}>Öz-Test</a>'
        '<button type="button" id="theme-toggle" class="theme-btn" aria-pressed="false" aria-label="Koyu temaya geç">☾ Koyu</button>'
        "</nav>"
        "</div>"
        "</header>"
    )


def _render_toc(headings: list[HeadingEntry]) -> tuple[str, str]:
    toc_items = [h for h in headings if h.level in (2, 3) and h.slug]
    if not toc_items:
        return "", ""
    li_html = "\n".join(
        f'<li class="toc-h{h.level}"><a href="#{html.escape(h.slug, quote=True)}">'
        f"{html.escape(h.text)}</a></li>"
        for h in toc_items
    )
    desktop = (
        '<aside class="toc-sidebar" aria-label="Sayfa içindekiler">'
        '<p class="toc-title">İçindekiler</p>'
        f'<ul class="toc-list">\n{li_html}\n</ul>'
        "</aside>"
    )
    mobile = (
        '<details class="toc-mobile">'
        "<summary>İçindekiler</summary>"
        f'<ul class="toc-list" style="margin-top:8px">\n{li_html}\n</ul>'
        "</details>"
    )
    return desktop, mobile


def _render_footer(docs_index_href: str) -> str:
    return (
        '<footer class="site-footer">'
        '<div class="site-footer-inner">'
        f'<span>akademik-ayna · Çevrimdışı dokümantasyon arşivi · '
        f'<a href="{html.escape(docs_index_href, quote=True)}">Tüm Dokümanlar</a></span>'
        "<span>İçerik: CC BY-SA 4.0 · Araçlar: MIT Lisansı</span>"
        "</div>"
        "</footer>"
    )


def _render_doc_page(
    meta: PageMeta,
    body_html: str,
    headings: list[HeadingEntry],
    prev_meta: PageMeta | None,
    next_meta: PageMeta | None,
) -> str:
    cur_dir = posixpath.dirname(meta.out_rel)
    docs_index_href = _rel_posix(cur_dir, "index.html")
    portal_href = _rel_posix(f"s/{cur_dir}" if cur_dir else "s", "index.html")
    toc_desktop, toc_mobile = _render_toc(headings)

    pager_parts: list[str] = []
    if prev_meta is not None:
        p_href = _rel_posix(cur_dir, prev_meta.out_rel)
        pager_parts.append(
            f'<a class="pager-prev" href="{html.escape(p_href, quote=True)}">'
            '<span class="pager-dir">← Önceki</span>'
            f'<span class="pager-title">{html.escape(prev_meta.title)}</span>'
            "</a>"
        )
    else:
        pager_parts.append("<span></span>")
    if next_meta is not None:
        n_href = _rel_posix(cur_dir, next_meta.out_rel)
        pager_parts.append(
            f'<a class="pager-next" href="{html.escape(n_href, quote=True)}">'
            '<span class="pager-dir">Sonraki →</span>'
            f'<span class="pager-title">{html.escape(next_meta.title)}</span>'
            "</a>"
        )
    else:
        pager_parts.append("<span></span>")

    css = _common_css()
    title_esc = html.escape(f"{meta.title} — akademik-ayna")
    desc_esc = html.escape(meta.summary, quote=True)
    topbar = _render_topbar(cur_dir, active="docs")
    footer = _render_footer(docs_index_href)

    return (
        "<!DOCTYPE html>\n"
        '<html lang="tr">\n'
        "<head>\n"
        '  <meta charset="UTF-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        f'  <meta name="description" content="{desc_esc}">\n'
        '  <meta name="color-scheme" content="light dark">\n'
        f"  <title>{title_esc}</title>\n"
        f"  {_THEME_HEAD_JS}\n"
        f"  <style>\n{css}\n  </style>\n"
        "</head>\n"
        "<body>\n"
        '  <a class="skip-link" href="#main-content">İçeriğe geç</a>\n'
        f"  {topbar}\n"
        '  <div class="page-shell">\n'
        '    <nav class="breadcrumb" aria-label="Sayfa konumu">\n'
        f'      <a href="{html.escape(portal_href, quote=True)}">Portal</a>'
        '<span aria-hidden="true">/</span>'
        f'<a href="{html.escape(docs_index_href, quote=True)}">Dokümanlar</a>'
        '<span aria-hidden="true">/</span>'
        f'<span>{html.escape(meta.category_label)}</span>'
        '<span aria-hidden="true">/</span>'
        f'<span>{html.escape(meta.title)}</span>\n'
        "    </nav>\n"
        '    <div class="doc-layout">\n'
        '      <main id="main-content">\n'
        '        <article class="doc-card prose">\n'
        '          <div class="doc-meta-bar">\n'
        f'            <span class="cat-pill">{html.escape(meta.category_label)}</span>\n'
        f'            <span class="source-pill">~{meta.reading_minutes} dk okuma</span>\n'
        f'            <span class="source-pill">{html.escape(meta.source_rel)}</span>\n'
        "          </div>\n"
        f"          {toc_mobile}\n"
        f"          {body_html}\n"
        "        </article>\n"
        f'        <nav class="pager" aria-label="Önceki ve sonraki dokümanlar">\n'
        f"          {''.join(pager_parts)}\n"
        "        </nav>\n"
        "      </main>\n"
        f"      {toc_desktop}\n"
        "    </div>\n"
        "  </div>\n"
        f"  {footer}\n"
        f"  {_THEME_BODY_JS}\n"
        '  <script>(function(){document.querySelectorAll("pre").forEach(function(p){var c=p.querySelector("code");if(!c)return;var b=document.createElement("button");b.type="button";b.textContent="Kopyala";b.style.cssText="float:right;font-size:0.72rem;padding:2px 8px;border-radius:6px;border:1px solid #94a3b8;background:transparent;color:inherit;cursor:pointer;margin:-2px 0 4px 8px;";b.addEventListener("click",function(){if(navigator.clipboard){navigator.clipboard.writeText(c.innerText).then(function(){b.textContent="Kopyalandı";setTimeout(function(){b.textContent="Kopyala";},1400);});}});p.insertBefore(b,p.firstChild);});})();</script>\n'
        "</body>\n"
        "</html>\n"
    )


def _render_index_page(pages: list[PageMeta], image_count: int) -> str:
    # Kategoriye göre grupla
    grouped: dict[str, list[PageMeta]] = {}
    for p in pages:
        grouped.setdefault(p.category_key, []).append(p)

    sorted_cats = sorted(grouped.keys(), key=lambda k: (CATEGORY_ORDER.get(k, 999), k))

    filter_chips: list[str] = [
        '<button type="button" class="filter-chip active" data-cat="">Tümü</button>'
    ]
    for ck in sorted_cats:
        label = CATEGORY_LABELS.get(ck, ck)
        filter_chips.append(
            f'<button type="button" class="filter-chip" data-cat="{html.escape(ck, quote=True)}">'
            f"{html.escape(label)} ({len(grouped[ck])})</button>"
        )

    sections_html: list[str] = []
    for ck in sorted_cats:
        label = CATEGORY_LABELS.get(ck, ck)
        tiles: list[str] = []
        for p in grouped[ck]:
            tiles.append(
                f'<a class="doc-tile" href="{html.escape(p.out_rel, quote=True)}">'
                f'<span class="doc-tile-cat">{html.escape(p.category_label)}</span>'
                f'<span class="doc-tile-title">{html.escape(p.title)}</span>'
                f'<p class="doc-tile-summary">{html.escape(p.summary)}</p>'
                f'<span class="doc-tile-path">{html.escape(p.source_rel)}</span>'
                "</a>"
            )
        sections_html.append(
            f'<section class="cat-section" data-cat-section="{html.escape(ck, quote=True)}">'
            f'<h2>{html.escape(label)} <span class="cat-count">{len(grouped[ck])}</span></h2>'
            f'<div class="doc-grid">\n' + "\n".join(tiles) + "\n</div>"
            "</section>"
        )

    css = _common_css()
    topbar = _render_topbar("", active="docs")
    footer = _render_footer("index.html")

    inline_js = """
(function () {
  var data = window.AYNA_ARAMA || [];
  var input = document.getElementById('arama-girdisi');
  var clearBtn = document.getElementById('arama-temizle');
  var statusEl = document.getElementById('arama-durum');
  var resultsEl = document.getElementById('arama-sonuclari');
  var indexEl = document.getElementById('kategori-indeksi');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.filter-chip'));
  var activeCat = '';

  function trNorm(str) {
    if (!str) return '';
    var map = {
      'ç': 'c', 'Ç': 'c', 'ğ': 'g', 'Ğ': 'g',
      'ı': 'i', 'I': 'i', 'İ': 'i',
      'ö': 'o', 'Ö': 'o', 'ş': 's', 'Ş': 's',
      'ü': 'u', 'Ü': 'u'
    };
    var out = '';
    for (var i = 0; i < str.length; i++) {
      var ch = str[i];
      out += map[ch] || ch;
    }
    return out.toLowerCase()
      .replace(/\\u0307/g, '')
      .normalize('NFKD')
      .replace(/[\\u0300-\\u036f]/g, '')
      .replace(/[^a-z0-9]+/g, ' ')
      .trim();
  }

  function esc(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function render() {
    var qNorm = trNorm(input.value);
    var terms = qNorm ? qNorm.split(/\\s+/).filter(Boolean) : [];
    var sections = Array.prototype.slice.call(indexEl.querySelectorAll('.cat-section'));

    if (!terms.length) {
      resultsEl.hidden = true;
      resultsEl.innerHTML = '';
      indexEl.hidden = false;
      var shown = 0;
      sections.forEach(function (sec) {
        var cat = sec.getAttribute('data-cat-section');
        var visible = !activeCat || cat === activeCat;
        sec.hidden = !visible;
        if (visible) {
          shown += sec.querySelectorAll('.doc-tile').length;
        }
      });
      statusEl.textContent = shown + ' doküman listeleniyor.';
      return;
    }

    var matches = [];
    for (var i = 0; i < data.length; i++) {
      var item = data[i];
      if (activeCat && item.kategoriKod !== activeCat) continue;
      var ok = true;
      var score = 0;
      var titleNorm = trNorm(item.baslik);
      for (var t = 0; t < terms.length; t++) {
        var term = terms[t];
        if (item.arama.indexOf(term) === -1) {
          ok = false;
          break;
        }
        if (titleNorm.indexOf(term) !== -1) score += 10;
        if (item.yol.toLowerCase().indexOf(term) !== -1) score += 3;
        score += 1;
      }
      if (ok) {
        matches.push({ item: item, score: score });
      }
    }

    matches.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      return a.item.yol.localeCompare(b.item.yol);
    });

    indexEl.hidden = true;
    resultsEl.hidden = false;
    statusEl.textContent = matches.length + ' eşleşen doküman bulundu.';

    if (!matches.length) {
      resultsEl.innerHTML = '<p style="grid-column:1/-1;color:var(--text-muted);font-weight:600;">Arama ölçütlerine uygun doküman bulunamadı.</p>';
      return;
    }

    var htmlParts = [];
    for (var m = 0; m < matches.length; m++) {
      var it = matches[m].item;
      htmlParts.push(
        '<a class="doc-tile" href="' + esc(it.yol) + '">' +
        '<span class="doc-tile-cat">' + esc(it.kategori) + '</span>' +
        '<span class="doc-tile-title">' + esc(it.baslik) + '</span>' +
        '<p class="doc-tile-summary">' + esc(it.ozet) + '</p>' +
        '<span class="doc-tile-path">' + esc(it.kaynak) + '</span>' +
        '</a>'
      );
    }
    resultsEl.innerHTML = htmlParts.join('');
  }

  input.addEventListener('input', render);
  clearBtn.addEventListener('click', function () {
    input.value = '';
    activeCat = '';
    chips.forEach(function (c) {
      c.classList.toggle('active', c.getAttribute('data-cat') === '');
    });
    document.addEventListener('keydown', function (ev) {
    if (ev.key === '/' && document.activeElement !== input && !/INPUT|TEXTAREA|SELECT/.test((document.activeElement && document.activeElement.tagName) || '')) {
      ev.preventDefault();
      input.focus();
    } else if (ev.key === 'Escape' && document.activeElement === input) {
      input.value = '';
      render();
      input.blur();
    }
  });

  render();
    input.focus();
  });
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      activeCat = chip.getAttribute('data-cat') || '';
      chips.forEach(function (c) {
        c.classList.toggle('active', c === chip);
      });
      document.addEventListener('keydown', function (ev) {
    if (ev.key === '/' && document.activeElement !== input && !/INPUT|TEXTAREA|SELECT/.test((document.activeElement && document.activeElement.tagName) || '')) {
      ev.preventDefault();
      input.focus();
    } else if (ev.key === 'Escape' && document.activeElement === input) {
      input.value = '';
      render();
      input.blur();
    }
  });

  render();
    });
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === '/' && document.activeElement !== input && !/INPUT|TEXTAREA|SELECT/.test((document.activeElement && document.activeElement.tagName) || '')) {
      ev.preventDefault();
      input.focus();
    } else if (ev.key === 'Escape' && document.activeElement === input) {
      input.value = '';
      render();
      input.blur();
    }
  });

  render();
})();
""".strip()

    return (
        "<!DOCTYPE html>\n"
        '<html lang="tr">\n'
        "<head>\n"
        '  <meta charset="UTF-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        '  <meta name="description" content="akademik-ayna tüm Markdown dokümantasyon arşivi ve Türkçe karakter duyarsız çevrimdışı tam metin arama.">\n'
        '  <meta name="color-scheme" content="light dark">\n'
        "  <title>Dokümantasyon Arşivi — akademik-ayna</title>\n"
        f"  {_THEME_HEAD_JS}\n"
        f"  <style>\n{css}\n  </style>\n"
        "</head>\n"
        "<body>\n"
        '  <a class="skip-link" href="#main-content">İçeriğe geç</a>\n'
        f"  {topbar}\n"
        '  <main class="page-shell" id="main-content">\n'
        '    <section class="index-hero">\n'
        "      <h1>Dokümantasyon Arşivi</h1>\n"
        "      <p>akademik-ayna deposundaki tüm rehberler, araştırmalar, saha istihbaratı raporları, araç şablonları ve veri dokümanları tek bir çevrimdışı ve aranabilir arşivde.</p>\n"
        '      <div class="stats-row">\n'
        f'        <span class="stat-chip">{len(pages)} Doküman</span>\n'
        f'        <span class="stat-chip">{len(sorted_cats)} Kategori</span>\n'
        f'        <span class="stat-chip">{image_count} Görsel</span>\n'
        '        <span class="stat-chip">Sıfır Harici Bağımlılık</span>\n'
        "      </div>\n"
        "    </section>\n"
        '    <section class="search-panel" aria-label="Tam metin arama">\n'
        '      <label class="search-label" for="arama-girdisi">Türkçe karakter duyarsız arama (ör. ogrenci, seffaflik, ombudsman, mevzuat)</label>\n'
        '      <div class="search-row">\n'
        '        <input id="arama-girdisi" class="search-input" type="search" placeholder="Başlık, konu, kavram veya dosya adı yazın…" autocomplete="off">\n'
        '        <button id="arama-temizle" class="search-clear" type="button">Temizle</button>\n'
        "      </div>\n"
        '      <div class="filter-chips" role="group" aria-label="Kategori filtresi">\n'
        f"        {' '.join(filter_chips)}\n"
        "      </div>\n"
        '      <p id="arama-durum" class="search-status" aria-live="polite"></p>\n'
        "    </section>\n"
        '    <div id="arama-sonuclari" class="results-grid" hidden></div>\n'
        '    <div id="kategori-indeksi">\n'
        + "\n".join(sections_html)
        + "\n    </div>\n"
        "  </main>\n"
        f"  {footer}\n"
        '  <script src="arama-indeksi.js"></script>\n'
        f"  <script>\n{inline_js}\n  </script>\n"
        f"  {_THEME_BODY_JS}\n"
        "</body>\n"
        "</html>\n"
    )


def _render_search_js(pages: list[PageMeta]) -> str:
    records = [
        {
            "yol": p.out_rel,
            "kaynak": p.source_rel,
            "baslik": p.title,
            "kategori": p.category_label,
            "kategoriKod": p.category_key,
            "ozet": p.summary,
            "arama": p.search_text,
        }
        for p in pages
    ]
    payload = json.dumps(records, ensure_ascii=False, indent=2)
    return (
        "/* akademik-ayna çevrimdışı arama indeksi — otomatik üretildi */\n"
        f"window.AYNA_ARAMA = {payload};\n"
    )


def discover_markdown_files(root: Path = ROOT) -> list[tuple[str, str]]:
    """
    Kök dosyalar ve içerik dizinlerindeki Markdown dosyalarını deterministik
    olarak toplar.

    Dönen öğeler: `(source_rel_posix, category_key)`.
    """
    found: list[tuple[str, str]] = []
    seen: set[str] = set()

    for rel in ROOT_FILES:
        p = root / rel
        if p.is_file():
            found.append((rel, "_kok"))
            seen.add(rel)

    for dir_name in CONTENT_DIRS:
        dp = root / dir_name
        if not dp.is_dir():
            continue
        md_paths = sorted(
            (p for p in dp.rglob("*.md") if p.is_file()),
            key=lambda p: p.relative_to(root).as_posix(),
        )
        for p in md_paths:
            rel = p.relative_to(root).as_posix()
            if rel not in seen:
                found.append((rel, dir_name))
                seen.add(rel)

    return found


def discover_images(images_dir: Path = IMAGES_SRC_DIR) -> list[str]:
    """`gorseller/` altındaki kopyalanacak görsel dosyalarını listeler."""
    if not images_dir.is_dir():
        return []
    rels = [
        p.relative_to(images_dir).as_posix()
        for p in images_dir.rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    ]
    return sorted(rels)


def build_site_outputs(root: Path = ROOT) -> tuple[dict[Path, bytes], int]:
    """
    Tüm HTML, JS ve görsel çıktılarını bellekte deterministik olarak üretir.

    Dönen değer: `(hedef_yol -> bytes, uretilen_sayfa_sayisi)`.
    """
    docs_dir = root / "docs"
    site_dir = docs_dir / "s"
    images_src_dir = root / "gorseller"
    images_dst_dir = docs_dir / "assets" / "gorseller"

    discovered = discover_markdown_files(root)
    site_pages: set[str] = {rel for rel, _ in discovered}
    image_rels = discover_images(images_src_dir)
    copied_images: set[str] = set(image_rels)

    rendered_docs: list[tuple[PageMeta, str, list[HeadingEntry]]] = []
    for source_rel, cat_key in discovered:
        md_path = root / source_rel
        md_text = md_path.read_text(encoding="utf-8")
        body_html, headings, title = render_markdown(
            md_text, source_rel, site_pages, copied_images
        )
        summary = _extract_summary(md_text, title)
        plain = _md_to_plain_text(md_text)
        cat_label = CATEGORY_LABELS.get(cat_key, cat_key)
        search_raw = f"{title} {cat_label} {source_rel} {plain}"
        search_norm = turkish_search_norm(search_raw)
        if len(search_norm) > MAX_SEARCH_TEXT_LEN:
            search_norm = search_norm[:MAX_SEARCH_TEXT_LEN].rsplit(" ", 1)[0]

        out_rel = source_rel[:-3] + ".html"
        word_count = len(plain.split())
        reading_min = max(1, round(word_count / 200))
        meta = PageMeta(
            source_rel=source_rel,
            out_rel=out_rel,
            category_key=cat_key,
            category_label=cat_label,
            title=title,
            summary=summary,
            search_text=search_norm,
            reading_minutes=reading_min,
        )
        rendered_docs.append((meta, body_html, headings))

    # Deterministik sıra: kategori sırası -> çıkış yolu
    rendered_docs.sort(
        key=lambda item: (CATEGORY_ORDER.get(item[0].category_key, 999), item[0].out_rel)
    )
    pages = [item[0] for item in rendered_docs]

    outputs: dict[Path, bytes] = {}
    for idx, (meta, body_html, headings) in enumerate(rendered_docs):
        prev_meta = pages[idx - 1] if idx > 0 else None
        next_meta = pages[idx + 1] if idx + 1 < len(pages) else None
        html_text = _render_doc_page(meta, body_html, headings, prev_meta, next_meta)
        outputs[site_dir / meta.out_rel] = html_text.replace("\r\n", "\n").encode("utf-8")

    index_html = _render_index_page(pages, image_count=len(image_rels))
    outputs[site_dir / "index.html"] = index_html.replace("\r\n", "\n").encode("utf-8")

    search_js = _render_search_js(pages)
    outputs[site_dir / "arama-indeksi.js"] = search_js.replace("\r\n", "\n").encode("utf-8")

    for img_rel in image_rels:
        src_img = images_src_dir / img_rel
        outputs[images_dst_dir / img_rel] = src_img.read_bytes()

    return outputs, len(pages)


def _iter_existing_files(directory: Path) -> Iterable[Path]:
    if not directory.is_dir():
        return []
    return sorted(p for p in directory.rglob("*") if p.is_file())


def check_outputs(expected: dict[Path, bytes], root: Path = ROOT) -> list[str]:
    """Mevcut disk durumu ile beklenen çıktıları birebir karşılaştırır."""
    errors: list[str] = []
    site_dir = root / "docs" / "s"
    images_dst_dir = root / "docs" / "assets" / "gorseller"

    for path in sorted(expected.keys()):
        rel = path.relative_to(root).as_posix()
        if not path.is_file():
            errors.append(f"[EKSIK] {rel}")
            continue
        actual = path.read_bytes()
        exp = expected[path]
        if path.suffix.lower() in {".html", ".js", ".css", ".json", ".svg"}:
            actual_cmp = actual.replace(b"\r\n", b"\n")
            exp_cmp = exp.replace(b"\r\n", b"\n")
        else:
            actual_cmp = actual
            exp_cmp = exp
        if actual_cmp != exp_cmp:
            errors.append(f"[FARKLI] {rel} (beklenen={len(exp)}B, mevcut={len(actual)}B)")

    for managed_dir in (site_dir, images_dst_dir):
        for existing in _iter_existing_files(managed_dir):
            if existing not in expected:
                rel = existing.relative_to(root).as_posix()
                errors.append(f"[FAZLA] {rel}")

    return errors


def write_outputs(expected: dict[Path, bytes], root: Path = ROOT) -> None:
    """Eski artık dosyaları temizleyerek tüm beklenen çıktıları yazar."""
    site_dir = root / "docs" / "s"
    images_dst_dir = root / "docs" / "assets" / "gorseller"

    for managed_dir in (site_dir, images_dst_dir):
        for existing in list(_iter_existing_files(managed_dir)):
            if existing not in expected:
                existing.unlink()

    for path in sorted(expected.keys()):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(expected[path])

    # Boş kalan alt dizinleri temizle
    for managed_dir in (site_dir, images_dst_dir):
        if managed_dir.is_dir():
            for d in sorted(managed_dir.rglob("*"), reverse=True):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="akademik-ayna statik dokümantasyon sitesi üreticisi (docs/s/)."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dosya yazmadan mevcut çıktıların birebir güncelliğini doğrula.",
    )
    args = parser.parse_args(argv)

    expected, page_count = build_site_outputs(ROOT)

    if args.check:
        errors = check_outputs(expected, ROOT)
        if errors:
            print(f"[HATA] {len(errors)} uyumsuzluk bulundu:")
            for err in errors:
                print(f"  - {err}")
            print("Güncellemek için: python araclar-ve-sablonlar/dogrulama-araclari/site_uret.py")
            return 1
        print(
            f"[TAMAM] docs/s/ ve docs/assets/gorseller/ güncel "
            f"({page_count} sayfa, toplam {len(expected)} dosya)."
        )
        return 0

    write_outputs(expected, ROOT)
    print(
        f"[TAMAM] {page_count} doküman sayfası üretildi "
        f"(toplam {len(expected)} dosya -> docs/s/ ve docs/assets/gorseller/)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
