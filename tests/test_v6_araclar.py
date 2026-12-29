"""v6.0.0 CLI araçları, web stüdyoları, sınav ve site_uret iyileştirmeleri birim testleri (MIT)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOKOL_CLI = ROOT / "araclar-ve-sablonlar" / "acik-veri-ve-hesaplayicilar" / "protokol_uretici.py"
DENETLEYICI_CLI = ROOT / "araclar-ve-sablonlar" / "acik-veri-ve-hesaplayicilar" / "dosya_hazirlik_denetleyici.py"
PROTOKOL_HTML = ROOT / "docs" / "protokol-studyosu.html"
KIYAS_HTML = ROOT / "docs" / "kurum-kiyas.html"
DENETLEYICI_HTML = ROOT / "docs" / "dosya-denetleyici.html"
QUIZ_HTML = ROOT / "docs" / "quiz.html"
DOC_SAMPLE_HTML = ROOT / "docs" / "s" / "README.html"

EXT_REF_RE = re.compile(r"""(?:<script[^>]+src|<link[^>]+href)\s*=\s*["']https?://""", re.I)


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", check=False)


def _make_synthetic_tckn(first_nine: str) -> str:
    digits = [int(ch) for ch in first_nine]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = (sum(digits) + d10) % 10
    return f"{first_nine}{d10}{d11}"


class TestProtokolUretici(unittest.TestCase):
    def test_list_succeeds(self) -> None:
        res = _run([sys.executable, str(PROTOKOL_CLI), "--list"])
        self.assertEqual(res.returncode, 0, res.stderr)
        for key in ("credit", "mutabakat", "yonerge"):
            self.assertIn(key, res.stdout)

    def test_credit_sample_passes_ethics(self) -> None:
        res = _run([sys.executable, str(PROTOKOL_CLI), "--type", "credit", "--sample", "--format", "json", "--check-ethics"])
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertEqual(data["etik_durum"], "UYGUN")
        self.assertEqual(data["kritik_uyari_sayisi"], 0)
        self.assertTrue(data["statement_tr"])
        self.assertTrue(data["statement_en"])

    def test_credit_detects_gift_and_ghost_authorship(self) -> None:
        bad_payload = {
            "proje_adi": "Test",
            "katilimcilar": [
                {"ad": "A", "yazar": True, "icmje_4_4": False, "roller": {"R04": "L"}},
                {"ad": "B", "yazar": False, "icmje_4_4": True, "roller": {"R03": "L", "R09": "E", "R13": "L"}},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.json"
            p.write_text(json.dumps(bad_payload), encoding="utf-8")
            res = _run([sys.executable, str(PROTOKOL_CLI), "--type", "credit", "--json-input", str(p), "--format", "json", "--check-ethics"])
        self.assertEqual(res.returncode, 1)
        data = json.loads(res.stdout)
        codes = {w["kod"] for w in data["uyarilar"]}
        self.assertIn("HEDIYE_YAZARLIK_ICMJE", codes)
        self.assertIn("HEDIYE_YAZARLIK_FON_KAYNAK", codes)
        self.assertIn("HAYALET_YAZARLIK_RISKI", codes)

    def test_mutabakat_sample_markdown_and_json(self) -> None:
        res_md = _run([sys.executable, str(PROTOKOL_CLI), "--type", "mutabakat", "--sample"])
        self.assertEqual(res_md.returncode, 0, res_md.stderr)
        self.assertIn("100/100", res_md.stdout)
        res_js = _run([sys.executable, str(PROTOKOL_CLI), "--type", "mutabakat", "--sample", "--format", "json"])
        self.assertEqual(res_js.returncode, 0, res_js.stderr)
        self.assertEqual(json.loads(res_js.stdout)["guvenlik_skoru"], 100)

    def test_mutabakat_low_score_warning(self) -> None:
        weak = {"universite": "X", "es_danisman_var": False, "tutanak_is_gunu": 10, "eposta_sla_is_gunu": 12, "taslak_sla_is_gunu": 30, "baglantiyi_kesme_siniri": False, "haftalik_saat_siniri": 60, "yillik_izin_is_gunu": 0, "gozden_gecirme_takvimi": False}
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "weak.json"
            p.write_text(json.dumps(weak), encoding="utf-8")
            res = _run([sys.executable, str(PROTOKOL_CLI), "--type", "mutabakat", "--json-input", str(p), "--format", "json"])
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertLess(data["guvenlik_skoru"], 40)
        self.assertEqual(data["guvenlik_duzeyi"], "Yüksek Risk")

    def test_yonerge_devlet_and_vakif(self) -> None:
        res_d = _run([sys.executable, str(PROTOKOL_CLI), "--type", "yonerge", "--sample"])
        self.assertEqual(res_d.returncode, 0, res_d.stderr)
        self.assertIn("Üniversite Senatosu", res_d.stdout)
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "vakif.json"
            p.write_text(json.dumps({"kurum_turu": "vakif", "universite_adi": "[Vakıf Üni.]", "moduller": ["misilleme_kalkan"]}), encoding="utf-8")
            res_v = _run([sys.executable, str(PROTOKOL_CLI), "--type", "yonerge", "--json-input", str(p)])
        self.assertEqual(res_v.returncode, 0, res_v.stderr)
        self.assertIn("TBK m. 417", res_v.stdout)
        self.assertIn("KDK kapsamı dışındadır", res_v.stdout)


class TestDosyaHazirlikDenetleyici(unittest.TestCase):
    def test_sample_markdown_and_json(self) -> None:
        res_md = _run([sys.executable, str(DENETLEYICI_CLI), "--sample"])
        self.assertEqual(res_md.returncode, 0, res_md.stderr)
        self.assertIn("Hazırlık Skoru", res_md.stdout)
        res_js = _run([sys.executable, str(DENETLEYICI_CLI), "--sample", "--format", "json"])
        self.assertEqual(res_js.returncode, 0, res_js.stderr)
        data = json.loads(res_js.stdout)
        self.assertGreaterEqual(data["hazirlik_skoru"], 80)
        self.assertEqual(data["durum"], "HAZIR")
        self.assertIn("iyuk_dava_suresi_60_gun", data["sure_hatirlatmalari"])

    def test_weak_non_chronological_and_unlawful_recording(self) -> None:
        events = [
            {"tarih": "2026-10-15", "ozet": "Gizli ses kaydı aldım", "kanit": "", "ebys_no": "", "tanik": ""},
            {"tarih": "2026-10-01", "ozet": "Önceki olay", "kanit": "", "ebys_no": "", "tanik": ""},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "events.json"
            p.write_text(json.dumps(events), encoding="utf-8")
            res = _run([sys.executable, str(DENETLEYICI_CLI), "--input", str(p), "--format", "json"])
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        self.assertFalse(data["ozet"]["kronolojik_sira"])
        self.assertTrue(data["ozet"]["izinsiz_kayit_uyari_satirlari"])
        self.assertLess(data["hazirlik_skoru"], 50)

    def test_anonymize_check_catches_synthetic_pii(self) -> None:
        tckn = _make_synthetic_tckn("100000001")
        events = [{"tarih": "2026-10-10", "ozet": f"kisi@kurum.com {tckn}", "kanit": "mail", "ebys_no": "1", "tanik": ""}]
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "pii.json"
            p.write_text(json.dumps(events), encoding="utf-8")
            res = _run([sys.executable, str(DENETLEYICI_CLI), "--input", str(p), "--anonymize-check", "--format", "json"])
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        turler = {f["tur"] for f in data["pii_bulgulari"]}
        self.assertIn("eposta", turler)
        self.assertIn("tckn", turler)

    def test_csv_input_supported(self) -> None:
        csv_text = "tarih,kanal,ozet,kanit,ebys_no,tanik\n2026-09-01,eposta,olay,mail,EBYS-1,var\n"
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "log.csv"
            p.write_text(csv_text, encoding="utf-8")
            res = _run([sys.executable, str(DENETLEYICI_CLI), "--input", str(p), "--format", "json"])
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(json.loads(res.stdout)["ozet"]["olay_sayisi"], 1)

    def test_export_anonymized_and_ics_and_adli_tatil(self) -> None:
        tckn = _make_synthetic_tckn("100000001")
        # 2026-06-05 + 60 gun = 2026-08-04 (adli tatil -> 2026-09-07 Pazartesi)
        events = [
            {
                "tarih": "2026-06-05",
                "kanal": "E-posta",
                "ozet": f"kisi@kurum.com ve ad.soyad@ornek.edu.tr ile {tckn}",
                "kanit": "mail",
                "ebys_no": "EBYS-2026-01",
                "tanik": "var",
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            in_p = Path(tmp) / "in.json"
            clean_p = Path(tmp) / "clean.json"
            ics_p = Path(tmp) / "deadlines.ics"
            in_p.write_text(json.dumps(events), encoding="utf-8")
            res = _run(
                [
                    sys.executable,
                    str(DENETLEYICI_CLI),
                    "--input",
                    str(in_p),
                    "--anonymize-check",
                    "--export-anonymized",
                    str(clean_p),
                    "--ics",
                    str(ics_p),
                    "--format",
                    "json",
                ]
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            data = json.loads(res.stdout)
            self.assertEqual(data["sure_hatirlatmalari"]["iyuk_dava_suresi_60_gun"], "2026-09-07")
            self.assertIn("Adli tatil", data["sure_hatirlatmalari"].get("iyuk_adli_tatil_veya_hafta_sonu_notu", ""))

            cleaned = json.loads(clean_p.read_text(encoding="utf-8"))
            self.assertEqual(cleaned["maskelenen_alan_sayisi"], 2)
            ozet = cleaned["olaylar"][0]["ozet"]
            self.assertIn("[MASKELENDI-EPOSTA]", ozet)
            self.assertIn("[MASKELENDI-TCKN]", ozet)
            self.assertIn("ad.soyad@ornek.edu.tr", ozet)
            self.assertNotIn("kisi@kurum.com", ozet)
            self.assertNotIn(tckn, ozet)

            ics_bytes = ics_p.read_bytes()
            self.assertIn(b"\r\n", ics_bytes)
            ics_text = ics_bytes.decode("utf-8")
            self.assertIn("BEGIN:VCALENDAR", ics_text)
            self.assertEqual(ics_text.count("BEGIN:VEVENT"), 4)
            self.assertIn("DTSTART;VALUE=DATE:20260907", ics_text)


class TestV6WebStudiosAndQuiz(unittest.TestCase):
    def test_protokol_studyosu_offline_and_themed(self) -> None:
        self.assertTrue(PROTOKOL_HTML.is_file())
        text = PROTOKOL_HTML.read_text(encoding="utf-8")
        self.assertIn("data-theme", text)
        self.assertIn("akademik-ayna-theme", text)
        self.assertIsNone(EXT_REF_RE.search(text))
        for dom_id in ("cr-table", "mt-score", "yn-preview"):
            self.assertIn(dom_id, text)

    def test_kurum_kiyas_offline_and_themed(self) -> None:
        self.assertTrue(KIYAS_HTML.is_file())
        text = KIYAS_HTML.read_text(encoding="utf-8")
        self.assertIn("data-theme", text)
        self.assertIn("akademik-ayna-theme", text)
        self.assertIsNone(EXT_REF_RE.search(text))
        for dom_id in ("kk-radar", "kk-bench", "kk-actions"):
            self.assertIn(dom_id, text)

    def test_dosya_denetleyici_offline_and_themed(self) -> None:
        self.assertTrue(DENETLEYICI_HTML.is_file())
        text = DENETLEYICI_HTML.read_text(encoding="utf-8")
        self.assertIn("data-theme", text)
        self.assertIn("akademik-ayna-theme", text)
        self.assertIn("basvuru-otopsisi-ve-kanit-zinciri.svg", text)
        self.assertIsNone(EXT_REF_RE.search(text))
        for dom_id in ("score-gauge", "events-tbody", "btn-redact", "btn-dl-ics"):
            self.assertIn(dom_id, text)

    def test_quiz_has_4_sections_and_32_questions(self) -> None:
        text = QUIZ_HTML.read_text(encoding="utf-8")
        self.assertIn("4 Bölüm × 8 Soru = 32 Soru", text)
        self.assertIn('id: "protokol"', text)
        self.assertIn('id: "P8"', text)

    def test_site_uret_reading_time_and_copy_button(self) -> None:
        text = DOC_SAMPLE_HTML.read_text(encoding="utf-8")
        self.assertIn("dk okuma", text)
        self.assertIn("Kopyala", text)


class TestV61VisualsAndCitations(unittest.TestCase):
    def test_new_visuals_exist_in_gorseller_and_docs_assets(self) -> None:
        assets = (
            "kurumsal-olgunluk-radari.jpg",
            "acik-veri-gozlemevi.svg",
            "protokol-ve-credit-studyosu.svg",
            "guvencesiz-emek-ve-sozlesme-dengesi.svg",
            "yargi-ictihat-ve-hukuki-ilkeler.svg",
            "basvuru-otopsisi-ve-kanit-zinciri.svg",
        )
        for name in assets:
            src = ROOT / "gorseller" / name
            dst = ROOT / "docs" / "assets" / name
            self.assertTrue(src.is_file() and src.stat().st_size > 0, f"Eksik/bos gorsel: {src}")
            self.assertTrue(dst.is_file() and dst.stat().st_size > 0, f"Eksik/bos kopya: {dst}")

    def test_verified_quotes_anthology_and_generated_html(self) -> None:
        md_path = ROOT / "kaynakca" / "dogrulanmis-alintilar-ve-hukuki-ilkeler.md"
        html_path = ROOT / "docs" / "s" / "kaynakca" / "dogrulanmis-alintilar-ve-hukuki-ilkeler.html"
        self.assertTrue(md_path.is_file(), "Alinti antolojisi eksik")
        md_text = md_path.read_text(encoding="utf-8")
        quote_count = sum(1 for line in md_text.splitlines() if line.startswith('> **"'))
        self.assertGreaterEqual(quote_count, 20, f"Beklenen >=20 alinti blogu, bulunan: {quote_count}")
        self.assertTrue(html_path.is_file(), "Uretilen HTML alinti sayfasi eksik")


if __name__ == "__main__":
    unittest.main()
