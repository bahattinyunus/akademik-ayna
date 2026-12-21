"""
seffaflik_raporu_dogrulayici.py için sıfır bağımlılıklı unittest paketi (MIT Lisansı).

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

import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "araclar-ve-sablonlar" / "acik-veri-ve-hesaplayicilar"
VALIDATOR_SCRIPT = DATA_DIR / "seffaflik_raporu_dogrulayici.py"
SAMPLE_JSON = DATA_DIR / "ornek_seffaflik_raporu.json"


def _load_validator():
    spec = importlib.util.spec_from_file_location("seffaflik_raporu_dogrulayici", VALIDATOR_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {VALIDATOR_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["seffaflik_raporu_dogrulayici"] = module
    spec.loader.exec_module(module)
    return module


dogrulayici = _load_validator()


def _load_sample_copy() -> dict:
    return copy.deepcopy(json.loads(SAMPLE_JSON.read_text(encoding="utf-8")))


class TestSeffaflikDogrulayici(unittest.TestCase):
    def test_sample_report_passes_with_zero_errors(self) -> None:
        data = _load_sample_copy()
        result = dogrulayici.validate_report(data)
        self.assertTrue(result["gecerli"], msg=result["hatalar"])
        self.assertEqual(result["hata_sayisi"], 0)
        self.assertEqual(result["hatalar"], [])

    def test_missing_required_field_is_caught(self) -> None:
        data = _load_sample_copy()
        del data["kurum_kodu"]
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any(err["kural"] == "required" and "kurum_kodu" in err["yol"] for err in result["hatalar"]),
            msg=result["hatalar"],
        )

    def test_asgari_esik_k_below_10_is_caught(self) -> None:
        data = _load_sample_copy()
        data["gizlilik_politikasi"]["asgari_esik_k"] = 9
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any("asgari_esik_k" in err["yol"] for err in result["hatalar"]),
            msg=result["hatalar"],
        )

    def test_matrix_single_suppressed_cell_leakage_is_caught(self) -> None:
        data = _load_sample_copy()
        satirlar = data["birim_x_kanal_matrisi"]["satirlar"]
        satirlar[0]["onleyici_kanal"] = 20
        satirlar[0]["resmi_yonlendirme"] = 18
        satirlar[1]["onleyici_kanal"] = 17
        satirlar[1]["resmi_yonlendirme"] = "SUPPRESSED_K10"
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any(err["kural"] == "ikincil_bastirma_sizintisi" for err in result["hatalar"]),
            msg=result["hatalar"],
        )

    def test_matrix_open_small_cell_is_caught(self) -> None:
        data = _load_sample_copy()
        satirlar = data["birim_x_kanal_matrisi"]["satirlar"]
        satirlar[0]["onleyici_kanal"] = 33
        satirlar[0]["resmi_yonlendirme"] = 5
        satirlar[1]["onleyici_kanal"] = 15
        satirlar[1]["resmi_yonlendirme"] = 7
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any(err["kural"] == "k_anonimlik_kucuk_hucre" for err in result["hatalar"]),
            msg=result["hatalar"],
        )

    def test_basvuru_ozeti_inconsistent_total_is_caught(self) -> None:
        data = _load_sample_copy()
        data["basvuru_ozeti"]["toplam_basvuru"] = 999
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any(
                err["yol"] == "$.basvuru_ozeti" and err["kural"] == "tutarlilik_toplam"
                for err in result["hatalar"]
            ),
            msg=result["hatalar"],
        )

    def test_invalid_date_and_order_are_caught(self) -> None:
        data = _load_sample_copy()
        data["rapor_donemi"]["baslangic_tarihi"] = "2026-09-01"
        data["rapor_donemi"]["bitis_tarihi"] = "2025-08-31"
        data["rapor_donemi"]["yayim_tarihi"] = "2026-02-30"
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        rules = {err["kural"] for err in result["hatalar"]}
        self.assertIn("tarih_sirasi", rules)
        self.assertIn("format", rules)

    def test_misilleme_open_small_count_is_caught(self) -> None:
        data = _load_sample_copy()
        data["misilleme_ve_guvenlik"]["misilleme_bildirimi_sayisi"] = 3
        result = dogrulayici.validate_report(data)
        self.assertFalse(result["gecerli"])
        self.assertTrue(
            any(
                "misilleme_bildirimi_sayisi" in err["yol"]
                and err["kural"] == "k_anonimlik_kucuk_hucre"
                for err in result["hatalar"]
            ),
            msg=result["hatalar"],
        )

    def test_cli_text_and_json_exit_codes(self) -> None:
        proc_ok_text = subprocess.run(
            [sys.executable, str(VALIDATOR_SCRIPT), str(SAMPLE_JSON), "--format", "text"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc_ok_text.returncode, 0, msg=proc_ok_text.stderr)
        self.assertIn("GEÇERLİ", proc_ok_text.stdout)

        proc_ok_json = subprocess.run(
            [sys.executable, str(VALIDATOR_SCRIPT), str(SAMPLE_JSON), "--format", "json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc_ok_json.returncode, 0, msg=proc_ok_json.stderr)
        parsed_ok = json.loads(proc_ok_json.stdout)
        self.assertTrue(parsed_ok["gecerli"])
        self.assertEqual(parsed_ok["hata_sayisi"], 0)

        with tempfile.TemporaryDirectory() as tmp:
            bad_path = Path(tmp) / "bozuk.json"
            bad_data = _load_sample_copy()
            bad_data["gizlilik_politikasi"]["asgari_esik_k"] = 5
            bad_data["ek_alan"] = "yasak"
            bad_path.write_text(json.dumps(bad_data, ensure_ascii=False), encoding="utf-8")

            proc_bad_text = subprocess.run(
                [sys.executable, str(VALIDATOR_SCRIPT), str(bad_path), "--format", "text"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(proc_bad_text.returncode, 1)
            self.assertIn("GEÇERSİZ", proc_bad_text.stdout)

            proc_bad_json = subprocess.run(
                [sys.executable, str(VALIDATOR_SCRIPT), str(bad_path), "--format", "json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(proc_bad_json.returncode, 1)
            parsed_bad = json.loads(proc_bad_json.stdout)
            self.assertFalse(parsed_bad["gecerli"])
            self.assertGreaterEqual(parsed_bad["hata_sayisi"], 2)


if __name__ == "__main__":
    unittest.main()
