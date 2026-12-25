"""v2.0 CLI ve statik web senkronizasyon araçları için birim testleri (MIT Lisansı)."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DILEKCE_CLI = ROOT / "araclar-ve-sablonlar" / "acik-veri-ve-hesaplayicilar" / "dilekce_uretici.py"
SYNC_CLI = ROOT / "araclar-ve-sablonlar" / "dogrulama-araclari" / "site_senkronize.py"


class TestV2Tools(unittest.TestCase):
    def test_dilekce_list_succeeds(self) -> None:
        res = subprocess.run(
            [sys.executable, str(DILEKCE_CLI), "--list"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        for num in range(1, 15):
            self.assertIn(f"{num}", res.stdout)

    def test_dilekce_all_samples_succeed(self) -> None:
        for num in range(1, 15):
            res = subprocess.run(
                [sys.executable, str(DILEKCE_CLI), "--template", str(num), "--sample"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(res.returncode, 0, f"template {num} failed: {res.stderr}")
            self.assertIn("EBYS", res.stdout)

    def test_site_senkronize_check_passes(self) -> None:
        res = subprocess.run(
            [sys.executable, str(SYNC_CLI), "--check"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_sablon_verisi_js_integrity(self) -> None:
        import json

        sablon_path = ROOT / "docs" / "sablon-verisi.js"
        self.assertTrue(sablon_path.is_file(), "docs/sablon-verisi.js eksik")
        raw = sablon_path.read_text(encoding="utf-8")
        marker = "window.AKADEMIK_AYNA_SABLONLAR = "
        idx = raw.find(marker)
        self.assertNotEqual(idx, -1, "Global degisken tanimi bulunamadi")
        json_text = raw[idx + len(marker) :].strip().rstrip(";")
        data = json.loads(json_text)
        self.assertEqual(len(data["dilekceler"]), 14)
        self.assertEqual(len(data["iletisim"]), 12)
        self.assertIn("birim", data["ornek_iklim_csv"])
        self.assertEqual(data["ornek_seffaflik_json"]["sema_surumu"], "1.0.0")


if __name__ == "__main__":
    unittest.main()
