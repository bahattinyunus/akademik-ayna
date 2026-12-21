"""
harici_link_kontrol.py için ağsız unittest paketi (MIT Lisansı).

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
"""

from __future__ import annotations

import importlib.util
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = (
    REPO_ROOT
    / "araclar-ve-sablonlar"
    / "dogrulama-araclari"
    / "harici_link_kontrol.py"
)


def _load_module():
    spec = importlib.util.spec_from_file_location("harici_link_kontrol", SCRIPT_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {SCRIPT_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["harici_link_kontrol"] = module
    spec.loader.exec_module(module)
    return module


hlk = _load_module()


class _FakeResponse:
    def __init__(self, status: int) -> None:
        self.status = status

    def getcode(self) -> int:
        return self.status

    def __enter__(self) -> "_FakeResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        return False


class TestExtractAndExclude(unittest.TestCase):
    def test_extracts_md_csv_html_and_skips_fences(self) -> None:
        md_text = "\n".join(
            [
                "Resmî kaynak: [Mevzuat](https://www.mevzuat.gov.tr/MevzuatMetin/1.5.2547.pdf).",
                "```bash",
                "curl https://kodblogu.yok.gov.tr/ornek",
                "```",
                "~~~text",
                "https://tilde.resmigazete.gov.tr/icinde",
                "~~~",
                "Düz metin: https://www.yok.gov.tr/sayfa, ayrıca https://www.tihek.gov.tr/!",
                "Parantezli DOI: https://doi.org/10.1016/S0065-2601(08)00406-1",
            ]
        )
        urls = hlk.extract_urls_from_text(md_text, ".md")
        self.assertEqual(
            urls,
            [
                "https://www.mevzuat.gov.tr/MevzuatMetin/1.5.2547.pdf",
                "https://www.yok.gov.tr/sayfa",
                "https://www.tihek.gov.tr/",
                "https://doi.org/10.1016/S0065-2601(08)00406-1",
            ],
        )

        csv_text = 'id,url\n1,"https://www.ombudsman.gov.tr/rapor"\n'
        self.assertEqual(
            hlk.extract_urls_from_text(csv_text, ".csv"),
            ["https://www.ombudsman.gov.tr/rapor"],
        )

        html_text = '<a href="https://dergipark.org.tr/tr/">DergiPark</a>'
        self.assertEqual(
            hlk.extract_urls_from_text(html_text, ".html"),
            ["https://dergipark.org.tr/tr/"],
        )

    def test_exclusion_rules(self) -> None:
        excluded = [
            "https://ornek.edu.tr/sayfa",
            "https://www.ornek-universite.edu.tr/",
            "https://example.com/test",
            "https://cdn.example.invalid/app.js",
            "http://localhost:8000/docs",
            "http://127.0.0.1:5000/",
            "https://github.com/bahattinyunus/akademik-ayna",
            "https://github.com/bahattinyunus/akademik-ayna/blob/main/README.md",
            "https://vertexaisearch.cloud.google.com/grounding-api-redirect/abc",
        ]
        for url in excluded:
            with self.subTest(url=url):
                self.assertTrue(hlk.is_excluded_url(url))

        allowed = [
            "https://www.mevzuat.gov.tr/",
            "https://www.resmigazete.gov.tr/",
            "https://github.com/python/cpython",
        ]
        for url in allowed:
            with self.subTest(url=url):
                self.assertFalse(hlk.is_excluded_url(url))


class TestCollectAndDeduplicate(unittest.TestCase):
    def test_deduplicates_across_files_and_ignores_other_exts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "a.md").write_text(
                "https://www.mevzuat.gov.tr/ ve https://www.yok.gov.tr/\n"
                "https://www.mevzuat.gov.tr/\n"
                "https://example.com/atla\n",
                encoding="utf-8",
            )
            (root / "b.csv").write_text(
                'ad,kaynak\n"test","https://www.mevzuat.gov.tr/"\n',
                encoding="utf-8",
            )
            (root / "c.html").write_text(
                '<p><a href="https://www.tihek.gov.tr/">T</a></p>',
                encoding="utf-8",
            )
            (root / "yoksay.txt").write_text(
                "https://www.sayilmamali.org/\n",
                encoding="utf-8",
            )

            collected = hlk.collect_urls(root)
            self.assertEqual(
                list(collected.keys()),
                [
                    "https://www.mevzuat.gov.tr/",
                    "https://www.yok.gov.tr/",
                    "https://www.tihek.gov.tr/",
                ],
            )
            self.assertEqual(collected["https://www.mevzuat.gov.tr/"], ["a.md", "b.csv"])


class TestClassificationAndFallback(unittest.TestCase):
    def test_status_classification(self) -> None:
        self.assertEqual(hlk.classify_http_status(200), "ok")
        self.assertEqual(hlk.classify_http_status(301), "ok")
        self.assertEqual(hlk.classify_http_status(403), "warning")
        self.assertEqual(hlk.classify_http_status(429), "warning")
        self.assertEqual(hlk.classify_http_status(999), "warning")
        self.assertEqual(hlk.classify_http_status(404), "broken")
        self.assertEqual(hlk.classify_http_status(500), "broken")

    def test_head_fallback_to_get_on_405_and_403_warning(self) -> None:
        calls: list[str] = []

        def fake_urlopen(req, timeout=10.0):
            calls.append(req.get_method())
            if req.get_method() == "HEAD":
                raise urllib.error.HTTPError(req.full_url, 405, "Method Not Allowed", {}, None)
            return _FakeResponse(403)

        with mock.patch.object(hlk.urllib.request, "urlopen", side_effect=fake_urlopen):
            res = hlk.check_url("https://www.mevzuat.gov.tr/", ["a.md"], timeout=5.0)

        self.assertEqual(calls, ["HEAD", "GET"])
        self.assertEqual(res.status, "warning")
        self.assertEqual(res.code, 403)

    def test_head_fallback_to_get_succeeds_with_200(self) -> None:
        calls: list[str] = []

        def fake_urlopen(req, timeout=10.0):
            calls.append(req.get_method())
            if req.get_method() == "HEAD":
                raise urllib.error.HTTPError(req.full_url, 403, "Forbidden", {}, None)
            return _FakeResponse(200)

        with mock.patch.object(hlk.urllib.request, "urlopen", side_effect=fake_urlopen):
            res = hlk.check_url("https://www.yok.gov.tr/", ["a.md"], timeout=5.0)

        self.assertEqual(calls, ["HEAD", "GET"])
        self.assertEqual(res.status, "ok")
        self.assertEqual(res.code, 200)

    def test_429_classified_as_warning_not_broken(self) -> None:
        def fake_urlopen(req, timeout=10.0):
            raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {}, None)

        with mock.patch.object(hlk.urllib.request, "urlopen", side_effect=fake_urlopen):
            res = hlk.check_url("https://dergipark.org.tr/", ["a.md"], timeout=5.0)

        self.assertEqual(res.status, "warning")
        self.assertEqual(res.code, 429)


class TestCliBehavior(unittest.TestCase):
    def test_fail_on_broken_exit_codes_and_json_format(self) -> None:
        fake_sources = {"https://www.mevzuat.gov.tr/yok": ["test.md"]}

        def fake_broken(req, timeout=10.0):
            raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, None)

        buf = io.StringIO()
        with (
            mock.patch.object(hlk, "collect_urls", return_value=fake_sources),
            mock.patch.object(hlk.urllib.request, "urlopen", side_effect=fake_broken),
            redirect_stdout(buf),
        ):
            code_default = hlk.main(["--format", "json"])
        self.assertEqual(code_default, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(data["summary"]["broken"], 1)

        buf2 = io.StringIO()
        with (
            mock.patch.object(hlk, "collect_urls", return_value=fake_sources),
            mock.patch.object(hlk.urllib.request, "urlopen", side_effect=fake_broken),
            redirect_stdout(buf2),
        ):
            code_fail = hlk.main(["--format", "markdown", "--fail-on-broken"])
        self.assertEqual(code_fail, 1)
        self.assertIn("Kırık / Erişilemeyen Bağlantılar", buf2.getvalue())


if __name__ == "__main__":
    unittest.main()
