"""
iklim_analiz.py ve veri_ozetleyici.py için sıfır bağımlılıklı unittest paketi (MIT Lisansı).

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

import csv
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
IKLIM_DIR = REPO_ROOT / "araclar-ve-sablonlar" / "acik-veri-ve-hesaplayicilar"
IKLIM_SCRIPT = IKLIM_DIR / "iklim_analiz.py"
SAMPLE_CSV = IKLIM_DIR / "ornek_iklim_anketi_ozet.csv"
VERI_SCRIPT = REPO_ROOT / "veri-setleri" / "veri_ozetleyici.py"


def _load_iklim():
    spec = importlib.util.spec_from_file_location("iklim_analiz", IKLIM_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modül yüklenemedi: {IKLIM_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["iklim_analiz"] = module
    spec.loader.exec_module(module)
    return module


iklim_analiz = _load_iklim()


def _write_survey_csv(path: Path, rows: list[dict[str, object]]) -> None:
    fieldnames = ["birim_kodu", *iklim_analiz.ITEM_COLUMNS]
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _make_row(unit: str, default_score: int, overrides: dict[str, int] | None = None) -> dict[str, object]:
    row: dict[str, object] = {"birim_kodu": unit}
    for col in iklim_analiz.ITEM_COLUMNS:
        row[col] = default_score
    if overrides:
        row.update(overrides)
    return row


class TestIklimAnaliz(unittest.TestCase):
    def test_cli_suppression_statuses_on_sample_csv(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(IKLIM_SCRIPT),
                str(SAMPLE_CSV),
                "--min-k",
                "10",
                "--format",
                "json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        report = json.loads(proc.stdout)

        statuses = {item["birim_kodu"]: item["durum"] for item in report["birimler"]}
        self.assertEqual(statuses.get("BIRIM_C"), "SUPPRESSED_K10")
        self.assertEqual(statuses.get("BIRIM_B"), "SUPPRESSED_SECONDARY")
        self.assertEqual(statuses.get("BIRIM_A"), "YAYIMLANDI")

        genel = report["genel_toplam"]
        self.assertEqual(genel["birim_kodu"], "TUM_BIRIMLER")
        self.assertEqual(genel["durum"], "YAYIMLANDI")

    def test_zero_variance_cronbach_alpha_is_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "sifir_varyans.csv"
            rows = [_make_row("BIRIM_X", 3) for _ in range(10)]
            _write_survey_csv(csv_path, rows)

            records = iklim_analiz.load_survey_csv(csv_path)
            report = iklim_analiz.analyze_records(records, csv_path, min_k=10)
            boyutlar = report["birimler"][0]["boyutlar"]
            self.assertIsNotNone(boyutlar)
            for dim in boyutlar:
                with self.subTest(boyut=dim["boyut_kodu"]):
                    self.assertIsNone(dim["cronbach_alfa"])
                    self.assertEqual(dim["iqr"], 0.0)
                    self.assertEqual(dim["bottom_2_box_yuzde"], 0.0)

    def test_iqr_and_bottom_2_box_accuracy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "iqr_b2b.csv"
            # Boyut A (q01-q05) yanıtlayıcı ortalamaları: [1.0, 2.0, 4.0, 5.0]
            # R-7 doğrusal interpolasyon: Q1=1.75, Q3=4.25 -> IQR=2.50
            # Bottom-2-Box (1 veya 2): 20 yanıtın 10'u -> %50.0
            # Boyut B (q06-q10): 4 yanıtlayıcıdan 1'i tüm maddelere 1, diğerleri 4 -> %25.0
            b_overrides = {f"q{i:02d}": 4 for i in range(6, 11)}
            rows = [
                _make_row("BIRIM_T", 1, b_overrides),
                _make_row("BIRIM_T", 2, b_overrides),
                _make_row("BIRIM_T", 4, {f"q{i:02d}": 1 for i in range(6, 11)}),
                _make_row("BIRIM_T", 5, b_overrides),
            ]
            _write_survey_csv(csv_path, rows)

            records = iklim_analiz.load_survey_csv(csv_path)
            report = iklim_analiz.analyze_records(records, csv_path, min_k=1)
            dims = {d["boyut_kodu"]: d for d in report["birimler"][0]["boyutlar"]}

            self.assertEqual(dims["A"]["medyan"], 3.0)
            self.assertEqual(dims["A"]["iqr"], 2.5)
            self.assertEqual(dims["A"]["bottom_2_box_yuzde"], 50.0)
            self.assertEqual(dims["B"]["bottom_2_box_yuzde"], 25.0)


class TestVeriOzetleyici(unittest.TestCase):
    def test_exit_code_zero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(VERI_SCRIPT)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stdout + "\n" + proc.stderr)


if __name__ == "__main__":
    unittest.main()
