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
        for num in range(1, 12):
            self.assertIn(f"{num}", res.stdout)

    def test_dilekce_all_samples_succeed(self) -> None:
        for num in range(1, 12):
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


if __name__ == "__main__":
    unittest.main()
