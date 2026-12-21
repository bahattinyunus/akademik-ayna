#!/usr/bin/env python3
"""
akademik-ayna GitHub Pages (docs/) veri ve varlık senkronizasyon betiği (MIT Lisansı).

Sıfır bağımlılıkla (yalnızca Python 3.10+ standart kütüphanesi) çalışır:
1. `veri-setleri/dogrulanmis_saha_calismalari.csv` ve
   `veri-setleri/oruntu_frekans_ve_risk_haritasi.csv` dosyalarını okur.
2. `saha-istihbarati/resmi-sikayet-istatistikleri.md` raporundaki doğrulanmış
   ALO 170 (2011–2020 + 2022), KDK (2020–2025) ve TİHEK (2021–2025) sayılarını
   kaynak metne karşı teyit ederek deterministik `docs/data.js` dosyasını üretir.
3. Çevrimdışı olay günlüğü aracını `docs/arac.html` olarak kopyalar.
4. Seçili görselleri `docs/assets/` içine kopyalar.
5. `--check` bayrağı ile dosya yazmadan güncellik ve birebir eşitlik doğrulaması
   yapar; farklılık veya eksik dosya varsa çıkış kodu 1 döndürür.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
DOCS_DIR = ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"

STUDIES_CSV = ROOT / "veri-setleri" / "dogrulanmis_saha_calismalari.csv"
PATTERNS_CSV = ROOT / "veri-setleri" / "oruntu_frekans_ve_risk_haritasi.csv"
STATS_MD = ROOT / "saha-istihbarati" / "resmi-sikayet-istatistikleri.md"
TOOL_SRC = (
    ROOT
    / "araclar-ve-sablonlar"
    / "acik-veri-ve-hesaplayicilar"
    / "cevrimdisi-olay-gunlugu-ve-tani-araci.html"
)
TOOL_DST = DOCS_DIR / "arac.html"
DATA_JS = DOCS_DIR / "data.js"

ASSET_FILES = (
    "hero-akademik-ayna.jpg",
    "kok-neden-buzdagi.jpg",
    "cozum-mimarisi-ombudsman.jpg",
)

REPO_URL = "https://github.com/bahattinyunus/akademik-ayna"
BLOB_BASE = f"{REPO_URL}/blob/main/"

AXIS_DOC_MAP = {
    "OA": "vaka-taksonomisi/ogrenci-akademisyen.md",
    "AA": "vaka-taksonomisi/akademisyen-akademisyen.md",
    "AD": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md",
    "ID": "vaka-taksonomisi/idari-surecler.md",
}

AXIS_ORDER = ("OA", "AA", "AD", "ID")
RISK_ORDER = ("kritik", "yuksek", "orta_yuksek")


def _format_tr_int(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def _read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _count_md_files(directory: Path) -> int:
    return sum(
        1
        for p in directory.glob("*.md")
        if p.is_file() and p.name.lower() != "readme.md"
    )


def _count_numbered_h2(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    return len(re.findall(r"(?m)^##\s+\d+\.", text))


def _assert_in_stats(stats_text: str, raw_tokens: list[str]) -> None:
    missing = [tok for tok in raw_tokens if tok not in stats_text]
    if missing:
        raise ValueError(
            f"Kaynak raporda dogrulanamayan deger(ler) ({STATS_MD.name}): {missing}"
        )


def build_official_series(stats_text: str) -> dict[str, Any]:
    alo170_yillik = [
        {
            "yil": 2011,
            "deger": 2001,
            "not": "19 Mart–yıl sonu (Trakya Üniv. derlemesi)",
        },
        {"yil": 2012, "deger": 2850, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2013, "deger": 4870, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2014, "deger": 6659, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2015, "deger": 9005, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2016, "deger": 12877, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2017, "deger": 17418, "not": "Trakya Üniv. derlemesi"},
        {
            "yil": 2018,
            "deger": 18700,
            "not": "2011–2020 serisi zirvesi (Trakya Üniv. derlemesi)",
        },
        {"yil": 2019, "deger": 16703, "not": "Trakya Üniv. derlemesi"},
        {"yil": 2020, "deger": 11346, "not": "Trakya Üniv. derlemesi"},
        {
            "yil": 2022,
            "deger": 12182,
            "not": "Tekil yıllık veri (TİHEK / ÇSGB); %81 özel / %19 kamu",
        },
    ]

    alo170_kumulatif = [
        {"donem": "Kasım 2023", "deger": 133637, "not": "19 Mart 2011'den itibaren"},
        {"donem": "30 Kasım 2024", "deger": 144392, "not": "ÇSGB TBMM sunumu"},
        {"donem": "2024 sonu", "deger": 145308, "not": "Resmî yıl sonu toplamı"},
        {
            "donem": "Ağustos 2025",
            "deger": 164355,
            "not": "Bilgi edinme / TBMM gündemi (günde ort. 31 çalışan)",
        },
    ]

    kdk_yillik = [
        {
            "yil": 2020,
            "toplam": 90209,
            "universite_pay": None,
            "universite_sayi": None,
            "not": "Devredenlerle 94.039 (olağanüstü dönem zirvesi)",
        },
        {
            "yil": 2021,
            "toplam": 18843,
            "universite_pay": None,
            "universite_sayi": None,
            "not": "Üniversite alt kırılımı kamuya açık özetlerde yok",
        },
        {
            "yil": 2022,
            "toplam": 17816,
            "universite_pay": 6.65,
            "universite_sayi": 1185,
            "not": "Üniversite ve Fakülteler 1.185 (%6,65 — 3. sıra)",
        },
        {
            "yil": 2023,
            "toplam": 19317,
            "universite_pay": None,
            "universite_sayi": None,
            "not": "2013–2023 kümülatif toplam: 226.728",
        },
        {
            "yil": 2024,
            "toplam": 14762,
            "universite_pay": 6.69,
            "universite_sayi": 987,
            "not": "Üniversite ve Fakülteler 987 (%6,69 — 3. sıra); KPR tutum/davranış 484 (%15,27)",
        },
        {
            "yil": 2025,
            "toplam": 21034,
            "universite_pay": None,
            "universite_sayi": None,
            "not": "Yıllık +%42,49 artış; Kamu Personel Rejimi %30,40 (1. sıra)",
        },
    ]

    tihek_yillik = [
        {"yil": 2021, "toplam": 1185, "ihlal_karari": None, "ceza_tl": None, "not": ""},
        {
            "yil": 2022,
            "toplam": 2020,
            "ihlal_karari": None,
            "ceza_tl": None,
            "not": "Bazı ajans özetlerinde yaklaşık 2.200",
        },
        {
            "yil": 2023,
            "toplam": 2830,
            "ihlal_karari": None,
            "ceza_tl": None,
            "not": "Yasal idari para cezası sınırı: 5.958–89.571 TL",
        },
        {
            "yil": 2024,
            "toplam": 2837,
            "ihlal_karari": None,
            "ceza_tl": None,
            "not": "Münferit üst sınır karar örneği: 204.285 TL",
        },
        {
            "yil": 2025,
            "toplam": 4191,
            "ihlal_karari": 61,
            "ceza_tl": 9807830,
            "not": "+%48 artış; 61 ayrımcılık ihlal kararı, 9.807.830 TL idari para cezası",
        },
    ]

    # Kaynak markdown dosyasına karşı tüm sayısal değerleri teyit et
    required_tokens: list[str] = []
    for row in alo170_yillik:
        required_tokens.append(_format_tr_int(row["deger"]))
    for row in alo170_kumulatif:
        required_tokens.append(_format_tr_int(row["deger"]))
    for row in kdk_yillik:
        required_tokens.append(_format_tr_int(row["toplam"]))
        if row["universite_sayi"] is not None:
            required_tokens.append(_format_tr_int(row["universite_sayi"]))
    for row in tihek_yillik:
        required_tokens.append(_format_tr_int(row["toplam"]))
        if row["ceza_tl"] is not None:
            required_tokens.append(_format_tr_int(row["ceza_tl"]))
    required_tokens.extend(["6,85", "16,64", "9.807.830"])
    _assert_in_stats(stats_text, required_tokens)

    return {
        "alo170_yillik": alo170_yillik,
        "alo170_eksik_yillar": [2021, 2023, 2024, 2025],
        "alo170_kumulatif": alo170_kumulatif,
        "alo170_dagilim": {
            "baz_donem": "19 Mart 2011–30 Kasım 2024 (144.392 başvuru)",
            "ozel_sektor_yuzde": 81,
            "kamu_sektor_yuzde": 19,
            "cinsiyet_erkek_yuzde": 82,
            "cinsiyet_kadin_yuzde": 18,
            "en_sik_konular_yuzde": 50,
            "kamu_ici_ilk_uc": [
                {"kurum": "Hastaneler / sağlık kurumları", "yuzde": 16.64},
                {"kurum": "Millî Eğitim Bakanlığı (MEB)", "yuzde": 12.0},
                {"kurum": "Üniversite personeli", "yuzde": 6.85},
            ],
        },
        "kdk_yillik": kdk_yillik,
        "tihek_yillik": tihek_yillik,
    }


def build_payload() -> dict[str, Any]:
    studies_raw = _read_csv_rows(STUDIES_CSV)
    patterns_raw = _read_csv_rows(PATTERNS_CSV)
    stats_text = STATS_MD.read_text(encoding="utf-8")

    oruntuler: list[dict[str, Any]] = []
    for row in patterns_raw:
        eksen = row["eksen"].strip()
        sinyaller = [s.strip() for s in row["saha_sinyal_kaynaklari"].split(";") if s.strip()]
        oruntuler.append(
            {
                "baslik": row["baslik"].strip(),
                "birincil_kok_neden": row["birincil_kok_neden"].strip(),
                "cozum_dokumani": row["cozum_dokumani"].strip(),
                "eksen": eksen,
                "kod": row["kod"].strip(),
                "risk_seviyesi": row["risk_seviyesi"].strip(),
                "saha_sinyal_kaynaklari": sinyaller,
                "taksonomi_dokumani": AXIS_DOC_MAP.get(eksen, "vaka-taksonomisi/README.md"),
            }
        )

    saha_calismalari: list[dict[str, str]] = []
    for row in studies_raw:
        saha_calismalari.append(
            {
                "donem": row["donem"].strip(),
                "kapsam_ve_hedef": row["kapsam_ve_hedef"].strip(),
                "kayit_id": row["kayit_id"].strip(),
                "kaynak_rapor": row["kaynak_rapor"].strip(),
                "kurum_yazar": row["kurum_yazar"].strip(),
                "orneklem_veya_hacim": row["orneklem_veya_hacim"].strip(),
                "raporlanan_metrik": row["raporlanan_metrik"].strip(),
                "tur": row["tur"].strip(),
                "url_durumu": row["url_durumu"].strip(),
            }
        )

    eksen_risk_matrisi: dict[str, dict[str, int]] = {}
    for eksen in AXIS_ORDER:
        eksen_rows = [r for r in oruntuler if r["eksen"] == eksen]
        counts = Counter(r["risk_seviyesi"] for r in eksen_rows)
        eksen_risk_matrisi[eksen] = {
            "toplam": len(eksen_rows),
            "kritik": counts.get("kritik", 0),
            "yuksek": counts.get("yuksek", 0),
            "orta_yuksek": counts.get("orta_yuksek", 0),
        }

    risk_ozeti = Counter(r["risk_seviyesi"] for r in oruntuler)
    resmi_seriler = build_official_series(stats_text)

    arastirma_sayisi = _count_md_files(ROOT / "arastirmalar")
    saha_rapor_sayisi = _count_md_files(ROOT / "saha-istihbarati")
    dilekce_sayisi = _count_numbered_h2(ROOT / "araclar-ve-sablonlar" / "dilekce-iskeletleri.md")
    iletisim_sayisi = _count_numbered_h2(
        ROOT / "araclar-ve-sablonlar" / "iletisim-ve-sinir-koyma-sablonlari.md"
    )

    return {
        "eksen_risk_matrisi": eksen_risk_matrisi,
        "meta": {
            "blob_base": BLOB_BASE,
            "depo_url": REPO_URL,
            "derleme_tarihi": "2026-12-21",
            "kaynaklar": [
                "veri-setleri/dogrulanmis_saha_calismalari.csv",
                "veri-setleri/oruntu_frekans_ve_risk_haritasi.csv",
                "saha-istihbarati/resmi-sikayet-istatistikleri.md",
            ],
            "lisans_icerik": "CC BY-SA 4.0",
            "lisans_kod": "MIT",
            "surum": "v1.1",
        },
        "oruntuler": oruntuler,
        "ozet_kpi": {
            "alo170_kumulatif": 164355,
            "arastirma_rapor_sayisi": arastirma_sayisi,
            "dilekce_iskelet_sayisi": dilekce_sayisi,
            "iletisim_sablon_sayisi": iletisim_sayisi,
            "oruntu_sayisi": len(oruntuler),
            "saha_kayit_sayisi": len(saha_calismalari),
            "saha_rapor_sayisi": saha_rapor_sayisi,
            "universite_kamu_payi": 6.85,
        },
        "resmi_seriler": resmi_seriler,
        "risk_ozeti": {k: risk_ozeti.get(k, 0) for k in RISK_ORDER},
        "saha_calismalari": saha_calismalari,
    }


def render_data_js(payload: dict[str, Any]) -> bytes:
    json_str = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    content = (
        "/* Otomatik uretilmis dosya - elle duzenlemeyin.\n"
        " * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py\n"
        " */\n"
        f"window.AKADEMIK_AYNA_DATA = {json_str};\n"
    )
    return content.encode("utf-8")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="akademik-ayna docs/ portal verisi ve varlık senkronizasyon aracı."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dosya yazmadan docs/ çıktılarının kaynaklarla birebir güncel olduğunu kontrol eder.",
    )
    args = parser.parse_args()

    payload = build_payload()
    expected_data_js = render_data_js(payload)

    copy_pairs: list[tuple[Path, Path]] = [(TOOL_SRC, TOOL_DST)]
    for name in ASSET_FILES:
        copy_pairs.append((ROOT / "gorseller" / name, ASSETS_DIR / name))

    if args.check:
        errors: list[str] = []
        if not DATA_JS.exists():
            errors.append(f"[EKSIK] {DATA_JS.relative_to(ROOT).as_posix()}")
        elif DATA_JS.read_bytes() != expected_data_js:
            errors.append(
                f"[GUNCEL-DEGIL] {DATA_JS.relative_to(ROOT).as_posix()} yeniden uretilmeli"
            )
        else:
            print(f"[TAMAM] {DATA_JS.relative_to(ROOT).as_posix()}")

        for src, dst in copy_pairs:
            rel_dst = dst.relative_to(ROOT).as_posix()
            if not src.exists():
                errors.append(f"[KAYNAK-EKSIK] {src.relative_to(ROOT).as_posix()}")
            elif not dst.exists():
                errors.append(f"[EKSIK] {rel_dst}")
            elif dst.read_bytes() != src.read_bytes():
                errors.append(f"[GUNCEL-DEGIL] {rel_dst} kaynakla uyusmuyor")
            else:
                print(f"[TAMAM] {rel_dst}")

        if errors:
            print("-" * 55)
            for err in errors:
                print(f"  - {err}")
            return 1
        print("-" * 55)
        print("Tum docs/ dosyalari kaynaklarla birebir guncel (0 fark).")
        return 0

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    DATA_JS.write_bytes(expected_data_js)
    print(f"[YAZILDI] {DATA_JS.relative_to(ROOT).as_posix()} ({len(expected_data_js)} bayt)")

    for src, dst in copy_pairs:
        if not src.exists():
            print(f"[HATA] Kaynak bulunamadi: {src}", file=sys.stderr)
            return 1
        shutil.copyfile(src, dst)
        print(f"[KOPYALANDI] {dst.relative_to(ROOT).as_posix()} ({dst.stat().st_size} bayt)")

    kpi = payload["ozet_kpi"]
    print("-" * 55)
    print(
        f"Senkronizasyon tamamlandi: {kpi['oruntu_sayisi']} oruntu, "
        f"{kpi['saha_kayit_sayisi']} saha kaydi, "
        f"{kpi['arastirma_rapor_sayisi']} arastirma + {kpi['saha_rapor_sayisi']} istihbarat raporu."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
