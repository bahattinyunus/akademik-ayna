#!/usr/bin/env python3
"""
akademik-ayna saha ve açık bilim veri setleri doğrulama ve özet aracı (MIT Lisansı).

Sıfır bağımlılıkla `veri-setleri/*.csv` ve `veri_cekme_ozeti.json` dosyalarını doğrular:
1. Zorunlu sütunlar, boş olmayan anahtar alanlar ve benzersiz kimlikler
2. Depo içi göreli referans yollarının varlığı (`kaynak_rapor`, `cozum_dokumani`)
3. Taksonomi eksen dağılımı ve 30 örüntü kodu benzersizlik kontrolü
4. Yıl/sayı aralıkları ve enum tutarlılığı (`politika_duzeyi`, `acik_erisim`, `merci_grubu`)
5. `--json` bayrağıyla makinece okunabilir özet çıktı
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

STUDIES_CSV = HERE / "dogrulanmis_saha_calismalari.csv"
PATTERNS_CSV = HERE / "oruntu_frekans_ve_risk_haritasi.csv"
OPENALEX_CSV = HERE / "akademik_literatur_openalex.csv"
TREND_CSV = HERE / "literatur_yillik_trend_openalex.csv"
PUBMED_CSV = HERE / "pubmed_akademik_mobbing.csv"
INSTITUTIONS_CSV = HERE / "turkiye_universiteleri_acik_envanter.csv"
ICTIHAT_CSV = HERE / "yargi_ictihat_veritabani.csv"
ZAMAN_SERISI_CSV = HERE / "resmi_sikayet_zaman_serisi.csv"
SUMMARY_JSON = HERE / "veri_cekme_ozeti.json"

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

REQUIRED_OPENALEX_COLS = {
    "openalex_id",
    "doi",
    "yil",
    "baslik",
    "dergi_veya_kaynak",
    "tur",
    "dil",
    "acik_erisim",
    "atif_sayisi",
    "ulke_kodlari",
    "birincil_konu",
    "kategori",
}

REQUIRED_TREND_COLS = {
    "yil",
    "kuresel_akademik_mobbing",
    "turkiye_mobbing_genel",
    "turkiye_akademik_mobbing",
    "tip_egitimi_zorbalik",
}

REQUIRED_PUBMED_COLS = {
    "pmid",
    "pmcid",
    "doi",
    "yil",
    "baslik",
    "dergi",
    "acik_erisim",
    "atif_sayisi",
    "kapsam",
}

REQUIRED_INST_COLS = {
    "openalex_kurum_id",
    "ror_id",
    "kurum_adi",
    "sehir",
    "kurum_turu",
    "alan_adi",
    "yayin_sayisi",
    "atif_sayisi",
    "politika_duzeyi",
    "politika_birim_adi",
    "denetim_durumu",
}

REQUIRED_ICTIHAT_COLS = {
    "karar_id",
    "merci_grubu",
    "merci",
    "esas_veya_basvuru_no",
    "karar_no",
    "karar_tarihi",
    "yil",
    "sektor_veya_baglam",
    "sonuc_kategorisi",
    "sonuc_ozeti",
    "temel_ilke",
    "ilgili_mevzuat",
    "kaynak_rapor",
}

REQUIRED_ZS_COLS = {
    "seri_id",
    "kurum",
    "metrik_kodu",
    "donem",
    "yil",
    "deger",
    "birim",
    "aciklama",
    "kaynak_rapor",
}

VALID_POLICY_LEVELS = {"S1", "S2", "S3", "S4", "taranmadi"}
VALID_OA_VALUES = {"evet", "hayir"}
VALID_MERCI_GROUPS = {"AYM", "Danistay", "Yargitay", "Uyusmazlik", "KDK", "TIHEK"}
VALID_SONUC_CATS = {
    "ihlal_veya_kabul",
    "ret_veya_kabul_edilemezlik",
    "gorev_veya_usul",
    "kismen_tavsiye",
    "inceleme_dosyasi",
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
        rows = list(reader)
    if not rows:
        errors.append(f"[BOS-CSV] {path.name}")
    return rows


def _check_unique_id(
    rows: list[dict[str, str]],
    csv_name: str,
    col: str,
    errors: list[str],
) -> None:
    seen: set[str] = set()
    for idx, row in enumerate(rows, start=2):
        val = row.get(col, "").strip()
        if not val or val in seen:
            errors.append(f"[TEKRAR/BOS-ID] {csv_name}:{idx} ({col}) -> {val!r}")
        seen.add(val)


def _check_int(
    value: str,
    csv_name: str,
    line_no: int,
    col: str,
    min_val: int,
    max_val: int,
    errors: list[str],
) -> None:
    try:
        parsed = int(value.strip())
    except (ValueError, AttributeError):
        errors.append(f"[GECERSIZ-SAYI] {csv_name}:{line_no} ({col}) -> {value!r}")
        return
    if parsed < min_val or parsed > max_val:
        errors.append(
            f"[ARALIK-DISI] {csv_name}:{line_no} ({col}) -> {parsed} (beklenen {min_val}..{max_val})"
        )


def _check_float(
    value: str,
    csv_name: str,
    line_no: int,
    col: str,
    errors: list[str],
) -> None:
    try:
        float(value.strip())
    except (ValueError, AttributeError):
        errors.append(f"[GECERSIZ-SAYI] {csv_name}:{line_no} ({col}) -> {value!r}")


def _check_ref(
    rel_ref: str,
    csv_name: str,
    line_no: int,
    errors: list[str],
) -> None:
    ref = rel_ref.strip()
    if not ref or not (ROOT / ref).exists():
        errors.append(f"[KIRIK-REF] {csv_name}:{line_no} -> {ref!r}")


def validate_all() -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []

    studies = load_csv(STUDIES_CSV, REQUIRED_STUDY_COLS, errors)
    patterns = load_csv(PATTERNS_CSV, REQUIRED_PATTERN_COLS, errors)
    openalex = load_csv(OPENALEX_CSV, REQUIRED_OPENALEX_COLS, errors)
    trend = load_csv(TREND_CSV, REQUIRED_TREND_COLS, errors)
    pubmed = load_csv(PUBMED_CSV, REQUIRED_PUBMED_COLS, errors)
    institutions = load_csv(INSTITUTIONS_CSV, REQUIRED_INST_COLS, errors)
    ictihat = load_csv(ICTIHAT_CSV, REQUIRED_ICTIHAT_COLS, errors)
    zaman_serisi = load_csv(ZAMAN_SERISI_CSV, REQUIRED_ZS_COLS, errors)

    # 1. dogrulanmis_saha_calismalari.csv
    _check_unique_id(studies, STUDIES_CSV.name, "kayit_id", errors)
    for idx, row in enumerate(studies, start=2):
        _check_ref(row["kaynak_rapor"], STUDIES_CSV.name, idx, errors)

    # 2. oruntu_frekans_ve_risk_haritasi.csv
    _check_unique_id(patterns, PATTERNS_CSV.name, "kod", errors)
    for idx, row in enumerate(patterns, start=2):
        _check_ref(row["cozum_dokumani"], PATTERNS_CSV.name, idx, errors)

    # 3. akademik_literatur_openalex.csv
    _check_unique_id(openalex, OPENALEX_CSV.name, "openalex_id", errors)
    for idx, row in enumerate(openalex, start=2):
        _check_int(row["yil"], OPENALEX_CSV.name, idx, "yil", 1985, 2027, errors)
        _check_int(row["atif_sayisi"], OPENALEX_CSV.name, idx, "atif_sayisi", 0, 1_000_000, errors)
        if row["acik_erisim"].strip() not in VALID_OA_VALUES:
            errors.append(f"[GECERSIZ-OA] {OPENALEX_CSV.name}:{idx} -> {row['acik_erisim']!r}")
        if not row["baslik"].strip():
            errors.append(f"[BOS-BASLIK] {OPENALEX_CSV.name}:{idx}")

    # 4. literatur_yillik_trend_openalex.csv
    _check_unique_id(trend, TREND_CSV.name, "yil", errors)
    for idx, row in enumerate(trend, start=2):
        _check_int(row["yil"], TREND_CSV.name, idx, "yil", 1990, 2027, errors)
        for col in (
            "kuresel_akademik_mobbing",
            "turkiye_mobbing_genel",
            "turkiye_akademik_mobbing",
            "tip_egitimi_zorbalik",
        ):
            _check_int(row[col], TREND_CSV.name, idx, col, 0, 1_000_000, errors)

    # 5. pubmed_akademik_mobbing.csv
    _check_unique_id(pubmed, PUBMED_CSV.name, "pmid", errors)
    for idx, row in enumerate(pubmed, start=2):
        _check_int(row["yil"], PUBMED_CSV.name, idx, "yil", 1985, 2027, errors)
        _check_int(row["atif_sayisi"], PUBMED_CSV.name, idx, "atif_sayisi", 0, 1_000_000, errors)
        if row["acik_erisim"].strip() not in VALID_OA_VALUES:
            errors.append(f"[GECERSIZ-OA] {PUBMED_CSV.name}:{idx} -> {row['acik_erisim']!r}")

    # 6. turkiye_universiteleri_acik_envanter.csv
    for idx, row in enumerate(institutions, start=2):
        _check_int(row["yayin_sayisi"], INSTITUTIONS_CSV.name, idx, "yayin_sayisi", 0, 10_000_000, errors)
        _check_int(row["atif_sayisi"], INSTITUTIONS_CSV.name, idx, "atif_sayisi", 0, 50_000_000, errors)
        if row["politika_duzeyi"].strip() not in VALID_POLICY_LEVELS:
            errors.append(
                f"[GECERSIZ-SEVIYE] {INSTITUTIONS_CSV.name}:{idx} -> {row['politika_duzeyi']!r}"
            )
        if not row["kurum_adi"].strip():
            errors.append(f"[BOS-KURUM] {INSTITUTIONS_CSV.name}:{idx}")

    # 7. yargi_ictihat_veritabani.csv
    _check_unique_id(ictihat, ICTIHAT_CSV.name, "karar_id", errors)
    for idx, row in enumerate(ictihat, start=2):
        _check_int(row["yil"], ICTIHAT_CSV.name, idx, "yil", 2000, 2027, errors)
        if row["merci_grubu"].strip() not in VALID_MERCI_GROUPS:
            errors.append(f"[GECERSIZ-MERCI] {ICTIHAT_CSV.name}:{idx} -> {row['merci_grubu']!r}")
        if row["sonuc_kategorisi"].strip() not in VALID_SONUC_CATS:
            errors.append(
                f"[GECERSIZ-SONUC] {ICTIHAT_CSV.name}:{idx} -> {row['sonuc_kategorisi']!r}"
            )
        _check_ref(row["kaynak_rapor"], ICTIHAT_CSV.name, idx, errors)

    # 8. resmi_sikayet_zaman_serisi.csv
    _check_unique_id(zaman_serisi, ZAMAN_SERISI_CSV.name, "seri_id", errors)
    for idx, row in enumerate(zaman_serisi, start=2):
        _check_int(row["yil"], ZAMAN_SERISI_CSV.name, idx, "yil", 2000, 2027, errors)
        _check_float(row["deger"], ZAMAN_SERISI_CSV.name, idx, "deger", errors)
        _check_ref(row["kaynak_rapor"], ZAMAN_SERISI_CSV.name, idx, errors)

    # 9. veri_cekme_ozeti.json
    cekim_tarihi = "—"
    if not SUMMARY_JSON.exists():
        errors.append(f"[EKSIK-DOSYA] {SUMMARY_JSON.name}")
    else:
        try:
            meta = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
            cekim_tarihi = str(meta.get("cekim_tarihi", "—"))
        except json.JSONDecodeError as exc:
            errors.append(f"[JSON-HATA] {SUMMARY_JSON.name}: {exc}")

    summary = {
        "cekim_tarihi": cekim_tarihi,
        "csv_dosya_sayisi": 8,
        "toplam_satir": (
            len(studies)
            + len(patterns)
            + len(openalex)
            + len(trend)
            + len(pubmed)
            + len(institutions)
            + len(ictihat)
            + len(zaman_serisi)
        ),
        "saha_calismalari": {
            "toplam": len(studies),
            "tur_dagilimi": dict(sorted(Counter(r["tur"] for r in studies).items())),
            "url_durumu": dict(sorted(Counter(r["url_durumu"] for r in studies).items())),
        },
        "oruntuler": {
            "toplam": len(patterns),
            "eksen_dagilimi": {
                k: sum(1 for r in patterns if r["eksen"] == k)
                for k in ("OA", "AA", "AD", "ID")
            },
            "risk_dagilimi": dict(sorted(Counter(r["risk_seviyesi"] for r in patterns).items())),
        },
        "openalex_literatur": {
            "toplam": len(openalex),
            "kategori_dagilimi": dict(sorted(Counter(r["kategori"] for r in openalex).items())),
            "acik_erisim": sum(1 for r in openalex if r["acik_erisim"] == "evet"),
            "acik_erisim_yuzde": round(
                100.0 * sum(1 for r in openalex if r["acik_erisim"] == "evet") / len(openalex),
                1,
            )
            if openalex
            else 0.0,
        },
        "literatur_trend": {
            "satir": len(trend),
            "yil_araligi": f"{trend[0]['yil']}-{trend[-1]['yil']}" if trend else "—",
        },
        "pubmed_literatur": {
            "toplam": len(pubmed),
            "kapsam_dagilimi": dict(sorted(Counter(r["kapsam"] for r in pubmed).items())),
            "acik_erisim": sum(1 for r in pubmed if r["acik_erisim"] == "evet"),
        },
        "turkiye_universiteleri": {
            "toplam": len(institutions),
            "politika_dogrulanan": sum(
                1 for r in institutions if r["denetim_durumu"] == "dogrulandi_edu_tr"
            ),
            "politika_duzeyi": dict(
                sorted(Counter(r["politika_duzeyi"] for r in institutions).items())
            ),
        },
        "yargi_ictihat": {
            "toplam": len(ictihat),
            "merci_dagilimi": dict(sorted(Counter(r["merci_grubu"] for r in ictihat).items())),
            "sonuc_dagilimi": dict(
                sorted(Counter(r["sonuc_kategorisi"] for r in ictihat).items())
            ),
        },
        "zaman_serisi": {
            "toplam": len(zaman_serisi),
            "kurum_dagilimi": dict(sorted(Counter(r["kurum"] for r in zaman_serisi).items())),
        },
        "hata_sayisi": len(errors),
    }
    return summary, errors


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="akademik-ayna veri setleri (8 CSV + üstveri JSON) doğrulama ve özet aracı."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Özet raporu JSON formatında stdout'a yazar.",
    )
    args = parser.parse_args()

    summary, errors = validate_all()

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 1 if errors else 0

    print("akademik-ayna acik veri seti ozeti (v5.0)")
    print("-" * 60)
    print(f"Son canli veri cekim tarihi       : {summary['cekim_tarihi']}")
    print(f"Toplam CSV dosyasi / satir sayisi : {summary['csv_dosya_sayisi']} dosya / {summary['toplam_satir']} satir")
    print()
    print(f"1. Dogrulanmis saha/resmi kayit   : {summary['saha_calismalari']['toplam']}")
    for k, v in summary["saha_calismalari"]["tur_dagilimi"].items():
        print(f"     - {k:<22}: {v}")
    print(f"2. Taksonomi oruntu kodu          : {summary['oruntuler']['toplam']}")
    for k in ("OA", "AA", "AD", "ID"):
        print(f"     - {k:<4}: {summary['oruntuler']['eksen_dagilimi'][k]} oruntu")
    print(
        f"3. OpenAlex akademik makale       : {summary['openalex_literatur']['toplam']} "
        f"(acik erisim: %{summary['openalex_literatur']['acik_erisim_yuzde']})"
    )
    print(
        f"4. OpenAlex yillik trend serisi   : {summary['literatur_trend']['satir']} satir "
        f"({summary['literatur_trend']['yil_araligi']})"
    )
    print(
        f"5. Europe PMC / PubMed makale     : {summary['pubmed_literatur']['toplam']} "
        f"(acik erisim: {summary['pubmed_literatur']['acik_erisim']})"
    )
    print(
        f"6. Turkiye universite envanteri   : {summary['turkiye_universiteleri']['toplam']} kurum "
        f"(.edu.tr dogrulanan: {summary['turkiye_universiteleri']['politika_dogrulanan']})"
    )
    print(f"     - seviye dagilimi: {summary['turkiye_universiteleri']['politika_duzeyi']}")
    print(f"7. Yargi/KDK/TIHEK ictihat kaydi  : {summary['yargi_ictihat']['toplam']}")
    print(f"     - merci dagilimi : {summary['yargi_ictihat']['merci_dagilimi']}")
    print(f"8. Resmi sikayet/YOK zaman serisi : {summary['zaman_serisi']['toplam']}")
    print("-" * 60)
    if errors:
        print(f"HATA ({len(errors)}):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("Veri seti dogrulamasi basarili (0 hata).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
