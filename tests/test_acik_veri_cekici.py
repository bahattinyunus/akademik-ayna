"""
acik_veri_cekici.py, 8 CSV veri seti ve Açık Veri Gözlemevi için
ağsız, sıfır bağımlılıklı unittest paketi (MIT Lisansı).
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FETCHER_PATH = ROOT / "veri-setleri" / "acik_veri_cekici.py"
VERI_SCRIPT = ROOT / "veri-setleri" / "veri_ozetleyici.py"
GOZLEMEVI_HTML = ROOT / "docs" / "veri-gozlemevi.html"
GOZLEMEVI_JS = ROOT / "docs" / "gozlemevi-verisi.js"


def _load_fetcher():
    spec = importlib.util.spec_from_file_location("acik_veri_cekici", FETCHER_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {FETCHER_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["acik_veri_cekici"] = module
    spec.loader.exec_module(module)
    return module


fetcher = _load_fetcher()


def _make_synthetic_tckn(first_nine: str) -> str:
    digits = [int(ch) for ch in first_nine]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = (sum(digits) + d10) % 10
    return f"{first_nine}{d10}{d11}"


class TestAcikVeriCekiciHelpers(unittest.TestCase):
    def test_sanitize_masks_pii_and_urls(self) -> None:
        tckn = _make_synthetic_tckn("100000001")
        raw = f"Test kisi@kurum.com +90 542 123 45 67 (0312) 456 78 90 {tckn} https://example.org/x\n<b>Baslik</b>"
        cleaned = fetcher.sanitize_text(raw)
        self.assertNotIn("kisi@kurum.com", cleaned)
        self.assertNotIn("542 123", cleaned)
        self.assertNotIn("456 78 90", cleaned)
        self.assertNotIn(tckn, cleaned)
        self.assertNotIn("https://", cleaned)
        self.assertNotIn("<b>", cleaned)
        self.assertIn("Baslik", cleaned)

    def test_relevance_filter_rejects_biological_mobbing(self) -> None:
        self.assertTrue(
            fetcher.is_relevant_academic_mobbing(
                "Workplace bullying and mobbing among faculty in Turkish universities",
                "Higher Education",
            )
        )
        self.assertTrue(
            fetcher.is_relevant_academic_mobbing(
                "Discrimination, Abuse, Harassment, and Burnout in Surgical Residency",
                "Medical Education",
            )
        )
        self.assertFalse(
            fetcher.is_relevant_academic_mobbing(
                "Anti-predator mobbing calls in passerine birds near the nest",
                "Animal Behavior",
            )
        )
        self.assertFalse(
            fetcher.is_relevant_academic_mobbing(
                "Cooperative mobbing response of corvids toward owls",
                "Ornithology",
            )
        )

    def test_id_and_domain_normalization(self) -> None:
        self.assertEqual(fetcher.normalize_openalex_id("https://openalex.org/W12345"), "W12345")
        self.assertEqual(fetcher.normalize_doi("https://doi.org/10.1000/xyz.123."), "10.1000/xyz.123")
        self.assertEqual(fetcher.normalize_ror_id("https://ror.org/04kwvgz42"), "04kwvgz42")
        self.assertEqual(fetcher.extract_domain("https://www.ankara.edu.tr/tr/"), "ankara.edu.tr")

    def test_parse_openalex_and_europepmc_mocked(self) -> None:
        oa_item = {
            "id": "https://openalex.org/W99999",
            "doi": "https://doi.org/10.1234/mobbing.2025",
            "publication_year": 2025,
            "title": "Academic mobbing in higher education institutions",
            "primary_topic": {"display_name": "Workplace Bullying and Harassment"},
            "primary_location": {"source": {"display_name": "Higher Education Journal"}},
            "authorships": [{"countries": ["TR"], "institutions": [{"country_code": "TR"}]}],
            "cited_by_count": 17,
            "open_access": {"is_oa": True},
            "language": "en",
            "type": "article",
        }
        parsed = fetcher.parse_openalex_work(oa_item, "turkiye_yuksekogretim")
        self.assertIsNotNone(parsed)
        assert parsed is not None
        self.assertEqual(parsed["openalex_id"], "W99999")
        self.assertEqual(parsed["doi"], "10.1234/mobbing.2025")
        self.assertEqual(parsed["acik_erisim"], "evet")
        self.assertEqual(parsed["ulke_kodlari"], "TR")

        epmc_item = {
            "pmid": "12345678",
            "pmcid": "PMC12345",
            "doi": "10.1186/test-2026",
            "pubYear": "2026",
            "title": "<i>Workplace bullying</i> among resident physicians in Turkey",
            "journalTitle": "BMC Medical Education",
            "isOpenAccess": "Y",
            "citedByCount": 5,
        }
        epmc_parsed = fetcher.parse_europepmc_item(epmc_item, "turkiye_saglik_akademi")
        self.assertIsNotNone(epmc_parsed)
        assert epmc_parsed is not None
        self.assertEqual(epmc_parsed["pmid"], "12345678")
        self.assertNotIn("<i>", epmc_parsed["baslik"])
        self.assertEqual(epmc_parsed["acik_erisim"], "evet")


class TestV5DatasetsAndObservatory(unittest.TestCase):
    def test_veri_ozetleyici_json_succeeds(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VERI_SCRIPT), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + "\n" + proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["csv_dosya_sayisi"], 8)
        self.assertEqual(data["hata_sayisi"], 0)
        self.assertEqual(data["oruntuler"]["toplam"], 30)
        self.assertGreaterEqual(data["saha_calismalari"]["toplam"], 44)
        self.assertGreaterEqual(data["turkiye_universiteleri"]["politika_dogrulanan"], 29)
        self.assertEqual(data["yargi_ictihat"]["toplam"], 35)
        self.assertEqual(data["literatur_trend"]["satir"], 27)

    def test_gozlemevi_js_and_offline_html(self) -> None:
        self.assertTrue(GOZLEMEVI_JS.is_file(), "docs/gozlemevi-verisi.js eksik")
        raw = GOZLEMEVI_JS.read_text(encoding="utf-8")
        marker = "window.AKADEMIK_AYNA_GOZLEMEVI = "
        idx = raw.find(marker)
        self.assertNotEqual(idx, -1)
        payload = json.loads(raw[idx + len(marker) :].strip().rstrip(";"))
        self.assertEqual(len(payload["ictihatlar"]), 35)
        self.assertEqual(len(payload["trend"]), 27)
        self.assertGreaterEqual(payload["meta"]["politika_dogrulanan_sayisi"], 29)

        self.assertTrue(GOZLEMEVI_HTML.is_file(), "docs/veri-gozlemevi.html eksik")
        html_text = GOZLEMEVI_HTML.read_text(encoding="utf-8")
        self.assertIn("data-theme", html_text)
        self.assertIn("akademik-ayna-theme", html_text)
        self.assertIsNone(
            re.search(r"""(?:<script[^>]+src|<link[^>]+href)\s*=\s*["']https?://""", html_text, re.I)
        )


if __name__ == "__main__":
    unittest.main()
