"""
kontroller.py için sıfır bağımlılıklı unittest paketi (MIT Lisansı).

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
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
KONTROLLER_PATH = (
    REPO_ROOT
    / "araclar-ve-sablonlar"
    / "dogrulama-araclari"
    / "kontroller.py"
)


def _load_kontroller():
    spec = importlib.util.spec_from_file_location("kontroller", KONTROLLER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {KONTROLLER_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["kontroller"] = module
    spec.loader.exec_module(module)
    return module


kontroller = _load_kontroller()


def _make_synthetic_tckn(first_nine: str) -> str:
    """İlk 9 haneden geçerli sağlama toplamlı sentetik 11 haneli numara üretir."""
    digits = [int(ch) for ch in first_nine]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = (sum(digits) + d10) % 10
    return f"{first_nine}{d10}{d11}"


def _make_synthetic_email(local: str, domain: str, tld: str) -> str:
    return local + chr(64) + domain + "." + tld


def _make_synthetic_mobile() -> str:
    return "".join(["+90", " ", "5", "4", "2", " ", "1", "2", "3", " ", "4", "5", " ", "6", "7"])


def _make_synthetic_landline() -> str:
    return "".join(["(", "0", "3", "1", "2", ")", " ", "4", "5", "6", " ", "7", "8", " ", "9", "0"])


class TestIsValidTckn(unittest.TestCase):
    def test_valid_synthetic_tckn(self) -> None:
        for prefix in ("100000001", "234567891", "987654321"):
            candidate = _make_synthetic_tckn(prefix)
            with self.subTest(prefix=prefix):
                self.assertEqual(len(candidate), 11)
                self.assertTrue(kontroller.is_valid_tckn(candidate))

    def test_invalid_checksum_rejected(self) -> None:
        valid = _make_synthetic_tckn("123456789")
        tampered_last = valid[:-1] + str((int(valid[-1]) + 1) % 10)
        tampered_tenth = valid[:9] + str((int(valid[9]) + 1) % 10) + valid[10]
        self.assertFalse(kontroller.is_valid_tckn(tampered_last))
        self.assertFalse(kontroller.is_valid_tckn(tampered_tenth))

    def test_leading_zero_and_length_and_non_digit(self) -> None:
        zero_prefix = "0" + _make_synthetic_tckn("123456789")[1:]
        self.assertFalse(kontroller.is_valid_tckn(zero_prefix))
        self.assertFalse(kontroller.is_valid_tckn("1234567890"))
        self.assertFalse(kontroller.is_valid_tckn("123456789012"))
        self.assertFalse(kontroller.is_valid_tckn("12345a78901"))
        self.assertFalse(kontroller.is_valid_tckn(""))


class TestGithubSlug(unittest.TestCase):
    def test_turkish_characters(self) -> None:
        raw = "İstanbul, ışık, şeffaflık, ğ, ö, ü, ç!"
        self.assertEqual(kontroller.github_slug(raw), "istanbul-ışık-şeffaflık-ğ-ö-ü-ç")

    def test_punctuation_and_inline_code_and_links(self) -> None:
        heading = "Bölüm 1: `min_k` ve [Anayasa](anayasa.md) — **Özet**?"
        self.assertEqual(kontroller.github_slug(heading), "bölüm-1-mink-ve-anayasa-özet")

    def test_capital_dotted_i_normalization(self) -> None:
        self.assertEqual(kontroller.github_slug("İç İletişim ve İlkeler"), "iç-iletişim-ve-ilkeler")


class TestExtractAnchors(unittest.TestCase):
    def test_skips_code_fence_comments_and_numbers_duplicates(self) -> None:
        markdown = "\n".join(
            [
                "# Giriş",
                "```bash",
                "# Bu bir bash yorumudur",
                "echo merhaba",
                "```",
                "~~~python",
                "# Bu da python yorumudur",
                "~~~",
                "## Giriş",
                "### Alt Başlık",
                "### Alt Başlık",
            ]
        )
        anchors = kontroller.extract_anchors(markdown)
        self.assertEqual(anchors, {"giriş", "giriş-1", "alt-başlık", "alt-başlık-1"})
        self.assertNotIn("bu-bir-bash-yorumudur", anchors)
        self.assertNotIn("bu-da-python-yorumudur", anchors)


class TestCheckPii(unittest.TestCase):
    def test_allowed_placeholder_domain_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            md = root / "temiz.md"
            placeholder = _make_synthetic_email("ornek", "ornek.edu", "tr")
            md.write_text(f"İletişim: {placeholder}\n", encoding="utf-8")
            with mock.patch.object(kontroller, "ROOT", root):
                errors = kontroller.check_pii([md])
            self.assertEqual(errors, [])

    def test_detects_email_mobile_landline_and_tckn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            md = root / "ornek.md"
            email_val = _make_synthetic_email("deneme.kullanici", "kurum-test", "org")
            mobile_val = _make_synthetic_mobile()
            landline_val = _make_synthetic_landline()
            tckn_val = _make_synthetic_tckn("135792468")
            md.write_text(
                "\n".join(
                    [
                        f"Eposta: {email_val}",
                        f"Cep: {mobile_val}",
                        f"Sabit: {landline_val}",
                        f"No: {tckn_val}",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            with mock.patch.object(kontroller, "ROOT", root):
                errors = kontroller.check_pii([md])
            joined = "\n".join(errors)
            self.assertEqual(len(errors), 4)
            self.assertIn("[PII-EPOSTA]", joined)
            self.assertIn("[PII-TELEFON]", joined)
            self.assertIn("[PII-SABIT-TEL]", joined)
            self.assertIn("[PII-TCKN]", joined)


class TestCheckJsonAndOfflineHtml(unittest.TestCase):
    def test_detects_invalid_json_and_external_script_html(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            bad_json = root / "bozuk.json"
            bad_json.write_text('{"anahtar": }', encoding="utf-8")
            ext_html = root / "cevrimici.html"
            ext_html.write_text(
                '<!doctype html><html><head><script src="https://cdn.example.invalid/app.js"></script></head></html>',
                encoding="utf-8",
            )
            with mock.patch.object(kontroller, "ROOT", root):
                errors = kontroller.check_json_and_offline_html([bad_json, ext_html])
            joined = "\n".join(errors)
            self.assertEqual(len(errors), 2)
            self.assertIn("[JSON-HATA]", joined)
            self.assertIn("[HTML-HARICI-KAYNAK]", joined)

    def test_valid_json_and_offline_html_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            good_json = root / "tamam.json"
            good_json.write_text('{"durum": "ok"}', encoding="utf-8")
            offline_html = root / "cevrimdisi.html"
            offline_html.write_text(
                "<!doctype html><html><head><style>body{}</style></head><body><script>console.log(1);</script></body></html>",
                encoding="utf-8",
            )
            with mock.patch.object(kontroller, "ROOT", root):
                errors = kontroller.check_json_and_offline_html([good_json, offline_html])
            self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
