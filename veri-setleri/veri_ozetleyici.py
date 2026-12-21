#!/usr/bin/env python3
"""
akademik-ayna saha veri setleri doğrulama ve özet aracı (MIT Lisansı).

Sıfır bağımlılıkla `veri-setleri/*.csv` dosyalarını doğrular:
1. Zorunlu sütunlar ve boş olmayan hücreler
2. Depo içi göreli referans yollarının varlığı
3. Taksonomi eksen dağılımı ve 30 örüntü kodu benzersizlik kontrolü
4. Kaynak türüne göre özet istatistik raporu
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

STUDIES_CSV = HERE / "dogrulanmis_saha_calismalari.csv"
PATTERNS_CSV = HERE / "oruntu_frekans_ve_risk_haritasi.csv"

REQUIRED_STUDY_COLS = {
    "kayit_id",
    "tur",
    "donem",
    "kurum_yazar",
    "kapsam_ve_hedef",
    "orneklem_veya_hacim",
    "raporlanan_metrik",
    "kaynak_rapor",
    "url_durumu",
}

REQUIRED_PATTERN_COLS = {
    "kod",
    "eksen",
    "baslik",
    "saha_sinyal_kaynaklari",
    "risk_seviyesi",
    "birincil_kok_neden",
    "cozum_dokumani",
}


def load_csv(path: Path, required_cols: set[str], errors: list[str]) -> list[dict[str, str]]:
    if not path.exists():
        errors.append(f"[EKSIK-DOSYA] {path.name}")
        return []
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        header = set(reader.fieldnames or [])
        missing = required_cols - header
        if missing:
            errors.append(f"[EKSIK-SUTUN] {path.name}: {sorted(missing)}")
            return []
        return list(reader)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    errors: list[str] = []
    studies = load_csv(STUDIES_CSV, REQUIRED_STUDY_COLS, errors)
    patterns = load_csv(PATTERNS_CSV, REQUIRED_PATTERN_COLS, errors)

    study_ids: set[str] = set()
    for idx, row in enumerate(studies, start=2):
        kid = row["kayit_id"].strip()
        if not kid or kid in study_ids:
            errors.append(f"[TEKRAR/BOS-ID] {STUDIES_CSV.name}:{idx} -> {kid!r}")
        study_ids.add(kid)
        rel_ref = row["kaynak_rapor"].strip()
        if not (ROOT / rel_ref).exists():
            errors.append(f"[KIRIK-REF] {STUDIES_CSV.name}:{idx} -> {rel_ref}")

    pattern_codes: set[str] = set()
    for idx, row in enumerate(patterns, start=2):
        code = row["kod"].strip()
        if not code or code in pattern_codes:
            errors.append(f"[TEKRAR/BOS-KOD] {PATTERNS_CSV.name}:{idx} -> {code!r}")
        pattern_codes.add(code)
        rel_ref = row["cozum_dokumani"].strip()
        if not (ROOT / rel_ref).exists():
            errors.append(f"[KIRIK-REF] {PATTERNS_CSV.name}:{idx} -> {rel_ref}")

    print("akademik-ayna veri seti ozeti")
    print("-" * 55)
    print(f"Dogrulanmis saha/resmi veri kaydi : {len(studies)}")
    type_counts = Counter(r["tur"] for r in studies)
    for key, val in sorted(type_counts.items()):
        print(f"  - {key:<24}: {val}")
    url_counts = Counter(r["url_durumu"] for r in studies)
    print("URL dogrulama durumu:")
    for key, val in sorted(url_counts.items()):
        print(f"  - {key:<24}: {val}")

    print()
    print(f"Taksonomi oruntu kodu sayisi      : {len(patterns)}")
    axis_counts = Counter(r["eksen"] for r in patterns)
    for key in ("OA", "AA", "AD", "ID"):
        print(f"  - {key:<4}: {axis_counts.get(key, 0)} oruntu")
    risk_counts = Counter(r["risk_seviyesi"] for r in patterns)
    print("Risk seviyesi dagilimi:")
    for key, val in sorted(risk_counts.items()):
        print(f"  - {key:<12}: {val}")

    print("-" * 55)
    if errors:
        print(f"HATA ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("Veri seti dogrulamasi basarili (0 hata).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
