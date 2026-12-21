#!/usr/bin/env python3
"""
akademik-ayna harici bağlantı denetim aracı (MIT Lisansı).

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

Yalnızca Python 3.10+ standart kütüphanesi (urllib + ThreadPoolExecutor)
kullanarak depodaki .md, .csv ve .html dosyalarındaki harici http(s)://
bağlantılarını çıkarır, tekilleştirir ve HEAD -> GET geri düşüşüyle denetler.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[2]
IGNORED_PARTS = {".git", "__pycache__", ".venv", "venv"}
SCAN_EXTS = {".md", ".csv", ".html"}

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
URL_RE = re.compile(r"https?://[^\s<>'\"`\]]+")

WARNING_STATUS_CODES = {403, 429, 999}
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0.0.0 Safari/537.36 akademik-ayna-link-checker/1.0"
)
SELF_REPO_PREFIX = "github.com/bahattinyunus/akademik-ayna"
PLACEHOLDER_HOSTS = (
    "localhost",
    "127.0.0.1",
    "0.0.0.0",
    "::1",
    "ornek.",
    ".ornek",
    "ornek-",
    "-ornek.",
    "example.com",
    "example.org",
    "example.net",
    "example.edu",
    "example.invalid",
    "example.",
    ".example",
)


@dataclass(frozen=True)
class CheckResult:
    url: str
    status: str  # "ok" | "warning" | "broken"
    code: int | None
    method: str
    error: str
    sources: list[str]


def is_ignored(path: Path, root: Path = ROOT) -> bool:
    return any(part in IGNORED_PARTS for part in path.relative_to(root).parts)


def _strip_trailing_punctuation(url: str) -> str:
    url = url.rstrip(".,;:!?\"'>")
    while url.endswith(")") and url.count(")") > url.count("("):
        url = url[:-1].rstrip(".,;:!?\"'>")
    return url


def _strip_code_fences_lines(text: str) -> list[str]:
    result: list[str] = []
    in_fence = False
    fence_marker = ""
    for line in text.splitlines():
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
            result.append(line)
    return result


def is_excluded_url(url: str) -> bool:
    try:
        parsed = urllib.parse.urlsplit(url)
    except ValueError:
        return True

    if parsed.scheme.lower() not in {"http", "https"}:
        return True

    host = (parsed.hostname or "").lower().rstrip(".")
    if not host:
        return True

    if "vertexaisearch" in host:
        return True

    if host in {"localhost", "127.0.0.1", "0.0.0.0", "::1"}:
        return True

    labels = host.split(".")
    if any(
        label in {"ornek", "example"} or label.startswith(("ornek-", "example-"))
        for label in labels
    ):
        return True

    for token in PLACEHOLDER_HOSTS:
        if token in host:
            return True

    host_and_path = f"{host}{parsed.path}".lower().rstrip("/")
    if host_and_path == SELF_REPO_PREFIX or host_and_path.startswith(
        SELF_REPO_PREFIX + "/"
    ):
        return True

    return False


def extract_urls_from_text(text: str, suffix: str) -> list[str]:
    ext = suffix.lower()
    if ext == ".md":
        lines = _strip_code_fences_lines(text)
    else:
        lines = text.splitlines()

    urls: list[str] = []
    for line in lines:
        for match in URL_RE.finditer(line):
            cleaned = _strip_trailing_punctuation(match.group(0))
            # Yer tutucu şablonlar veya yarım URL'ler için temel kontrol
            if not cleaned or is_excluded_url(cleaned):
                continue
            urls.append(cleaned)
    return urls


def collect_urls(root: Path = ROOT) -> dict[str, list[str]]:
    url_sources: dict[str, list[str]] = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file() or is_ignored(p, root):
            continue
        if p.suffix.lower() not in SCAN_EXTS:
            continue
        rel = p.relative_to(root).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace")
        for url in extract_urls_from_text(text, p.suffix):
            sources = url_sources.setdefault(url, [])
            if rel not in sources:
                sources.append(rel)
    return url_sources


def classify_http_status(code: int) -> str:
    if 200 <= code < 400:
        return "ok"
    if code in WARNING_STATUS_CODES:
        return "warning"
    return "broken"


def _do_request(url: str, method: str, timeout: float) -> tuple[int, str]:
    req = urllib.request.Request(
        url,
        method=method,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        code = getattr(resp, "status", None)
        if code is None:
            code = resp.getcode()
        return int(code), ""


def check_url(url: str, sources: list[str], timeout: float = 10.0) -> CheckResult:
    last_code: int | None = None
    last_error = ""

    for method in ("HEAD", "GET"):
        try:
            code, _ = _do_request(url, method, timeout)
            status = classify_http_status(code)
            if status == "ok":
                return CheckResult(url, status, code, method, "", sources)
            last_code = code
            last_error = f"HTTP {code}"
            if method == "HEAD":
                continue
            return CheckResult(url, status, code, method, last_error, sources)
        except urllib.error.HTTPError as exc:
            code = int(exc.code)
            status = classify_http_status(code)
            last_code = code
            last_error = f"HTTP {code}"
            if method == "HEAD":
                continue
            return CheckResult(url, status, code, method, last_error, sources)
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            last_error = str(exc)
            if method == "HEAD":
                continue
            return CheckResult(url, "broken", last_code, method, last_error, sources)

    final_status = (
        classify_http_status(last_code) if last_code is not None else "broken"
    )
    return CheckResult(url, final_status, last_code, "GET", last_error, sources)


def run_checks(
    url_sources: dict[str, list[str]],
    *,
    max_urls: int | None = None,
    timeout: float = 10.0,
    workers: int = 8,
) -> list[CheckResult]:
    items: list[tuple[str, list[str]]] = list(url_sources.items())
    if max_urls is not None and max_urls >= 0:
        items = items[:max_urls]

    if not items:
        return []

    worker_count = max(1, min(workers, len(items)))
    results_by_url: dict[str, CheckResult] = {}

    with ThreadPoolExecutor(max_workers=worker_count) as executor:
        futures = {
            executor.submit(check_url, url, sources, timeout): url
            for url, sources in items
        }
        for future in as_completed(futures):
            result = future.result()
            results_by_url[result.url] = result

    return [results_by_url[url] for url, _ in items]


def _summarize(results: Iterable[CheckResult]) -> dict[str, int]:
    counts = {"total": 0, "ok": 0, "warning": 0, "broken": 0}
    for r in results:
        counts["total"] += 1
        counts[r.status] = counts.get(r.status, 0) + 1
    return counts


def format_markdown(results: list[CheckResult], total_discovered: int) -> str:
    counts = _summarize(results)
    lines = [
        "## Harici Bağlantı Denetim Özeti",
        "",
        f"- Toplam benzersiz URL (filtrelenmiş): **{total_discovered}**",
        f"- Denetlenen URL: **{counts['total']}**",
        f"- Başarılı (`2xx`/`3xx`): **{counts['ok']}**",
        f"- Uyarı (`403`/`429`/`999`): **{counts['warning']}**",
        f"- Kırık / Erişilemedi: **{counts['broken']}**",
    ]

    broken = [r for r in results if r.status == "broken"]
    warnings = [r for r in results if r.status == "warning"]

    if broken:
        lines.extend(
            [
                "",
                "### Kırık / Erişilemeyen Bağlantılar",
                "",
                "| URL | Durum | Kaynak Dosya(lar) |",
                "| --- | --- | --- |",
            ]
        )
        for r in broken:
            detail = r.error or (f"HTTP {r.code}" if r.code is not None else "Hata")
            src = ", ".join(r.sources[:3])
            if len(r.sources) > 3:
                src += f" (+{len(r.sources) - 3})"
            lines.append(f"| {r.url} | `{detail}` | `{src}` |")

    if warnings:
        lines.extend(
            [
                "",
                "### Uyarı Veren Bağlantılar (Kırık Sayılmadı)",
                "",
                "| URL | Kod | Kaynak Dosya(lar) |",
                "| --- | --- | --- |",
            ]
        )
        for r in warnings:
            code_str = f"HTTP {r.code}" if r.code is not None else "Uyarı"
            src = ", ".join(r.sources[:3])
            if len(r.sources) > 3:
                src += f" (+{len(r.sources) - 3})"
            lines.append(f"| {r.url} | `{code_str}` | `{src}` |")

    if not broken and not warnings:
        lines.extend(["", "Denetlenen tüm bağlantılar sorunsuz yanıt verdi."])

    return "\n".join(lines)


def format_json(results: list[CheckResult], total_discovered: int) -> str:
    payload = {
        "total_discovered": total_discovered,
        "summary": _summarize(results),
        "results": [asdict(r) for r in results],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="akademik-ayna harici http(s) bağlantı denetim aracı"
    )
    parser.add_argument(
        "--list-only",
        action="store_true",
        help="Ağ isteği yapmadan tekilleştirilmiş URL listesini yazdırır.",
    )
    parser.add_argument(
        "--max",
        dest="max_urls",
        type=int,
        default=None,
        help="Denetlenecek en fazla URL sayısı.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Her istek için zaman aşımı (saniye, varsayılan: 10).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=8,
        help="Eşzamanlı işçi sayısı (varsayılan: 8).",
    )
    parser.add_argument(
        "--format",
        dest="output_format",
        choices=("markdown", "json"),
        default="markdown",
        help="Çıktı biçimi (varsayılan: markdown).",
    )
    parser.add_argument(
        "--fail-on-broken",
        action="store_true",
        help="Kırık bağlantı bulunursa çıkış kodu 1 döndürür.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    args = build_parser().parse_args(argv)
    url_sources = collect_urls(ROOT)
    total_discovered = len(url_sources)

    if args.list_only:
        urls = list(url_sources.keys())
        if args.max_urls is not None and args.max_urls >= 0:
            urls = urls[: args.max_urls]
        if args.output_format == "json":
            payload = {
                "total_discovered": total_discovered,
                "urls": [
                    {"url": u, "sources": url_sources[u]} for u in urls
                ],
            }
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            for u in urls:
                print(u)
            print(f"\nToplam benzersiz URL: {total_discovered}")
        return 0

    results = run_checks(
        url_sources,
        max_urls=args.max_urls,
        timeout=args.timeout,
        workers=args.workers,
    )

    if args.output_format == "json":
        print(format_json(results, total_discovered))
    else:
        print(format_markdown(results, total_discovered))

    broken_count = sum(1 for r in results if r.status == "broken")
    if args.fail_on_broken and broken_count > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
