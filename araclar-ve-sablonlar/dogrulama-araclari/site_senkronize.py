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
import importlib.util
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
SABLON_JS = DOCS_DIR / "sablon-verisi.js"
GOZLEMEVI_JS = DOCS_DIR / "gozlemevi-verisi.js"

OPENALEX_CSV = ROOT / "veri-setleri" / "akademik_literatur_openalex.csv"
TREND_CSV = ROOT / "veri-setleri" / "literatur_yillik_trend_openalex.csv"
PUBMED_CSV = ROOT / "veri-setleri" / "pubmed_akademik_mobbing.csv"
INSTITUTIONS_CSV = ROOT / "veri-setleri" / "turkiye_universiteleri_acik_envanter.csv"
ICTIHAT_CSV = ROOT / "veri-setleri" / "yargi_ictihat_veritabani.csv"
ZAMAN_SERISI_CSV = ROOT / "veri-setleri" / "resmi_sikayet_zaman_serisi.csv"
CEKIM_OZETI_JSON = ROOT / "veri-setleri" / "veri_cekme_ozeti.json"

DILEKCE_PY = (
    ROOT
    / "araclar-ve-sablonlar"
    / "acik-veri-ve-hesaplayicilar"
    / "dilekce_uretici.py"
)
ILETISIM_MD = ROOT / "araclar-ve-sablonlar" / "iletisim-ve-sinir-koyma-sablonlari.md"
ORNEK_IKLIM_CSV = (
    ROOT
    / "araclar-ve-sablonlar"
    / "acik-veri-ve-hesaplayicilar"
    / "ornek_iklim_anketi_ozet.csv"
)
ORNEK_SEFFAFLIK_JSON = (
    ROOT
    / "araclar-ve-sablonlar"
    / "acik-veri-ve-hesaplayicilar"
    / "ornek_seffaflik_raporu.json"
)

TEXT_CHECK_EXTS = {".html", ".js", ".json", ".csv"}

ASSET_FILES = (
    "hero-akademik-ayna.jpg",
    "kok-neden-buzdagi.jpg",
    "cozum-mimarisi-ombudsman.jpg",
    "kurumsal-olgunluk-radari.jpg",
    "acik-veri-gozlemevi.svg",
    "protokol-ve-credit-studyosu.svg",
    "guvencesiz-emek-ve-sozlesme-dengesi.svg",
    "yargi-ictihat-ve-hukuki-ilkeler.svg",
    "basvuru-otopsisi-ve-kanit-zinciri.svg",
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
    oa_count = len(_read_csv_rows(OPENALEX_CSV)) if OPENALEX_CSV.exists() else 0
    pm_count = len(_read_csv_rows(PUBMED_CSV)) if PUBMED_CSV.exists() else 0
    inst_rows = _read_csv_rows(INSTITUTIONS_CSV) if INSTITUTIONS_CSV.exists() else []
    audited_inst_count = sum(
        1 for r in inst_rows if r.get("denetim_durumu", "").strip() == "dogrulandi_edu_tr"
    )
    ictihat_count = len(_read_csv_rows(ICTIHAT_CSV)) if ICTIHAT_CSV.exists() else 0
    zs_count = len(_read_csv_rows(ZAMAN_SERISI_CSV)) if ZAMAN_SERISI_CSV.exists() else 0

    return {
        "eksen_risk_matrisi": eksen_risk_matrisi,
        "meta": {
            "blob_base": BLOB_BASE,
            "depo_url": REPO_URL,
            "derleme_tarihi": "2026-12-25",
            "kaynaklar": [
                "veri-setleri/dogrulanmis_saha_calismalari.csv",
                "veri-setleri/oruntu_frekans_ve_risk_haritasi.csv",
                "veri-setleri/akademik_literatur_openalex.csv",
                "veri-setleri/literatur_yillik_trend_openalex.csv",
                "veri-setleri/pubmed_akademik_mobbing.csv",
                "veri-setleri/turkiye_universiteleri_acik_envanter.csv",
                "veri-setleri/yargi_ictihat_veritabani.csv",
                "veri-setleri/resmi_sikayet_zaman_serisi.csv",
                "saha-istihbarati/resmi-sikayet-istatistikleri.md",
            ],
            "lisans_icerik": "CC BY-SA 4.0",
            "lisans_kod": "MIT",
            "surum": "v6.1",
        },
        "oruntuler": oruntuler,
        "ozet_kpi": {
            "alo170_kumulatif": 164355,
            "arastirma_rapor_sayisi": arastirma_sayisi,
            "dilekce_iskelet_sayisi": dilekce_sayisi,
            "ictihat_sayisi": ictihat_count,
            "iletisim_sablon_sayisi": iletisim_sayisi,
            "literatur_openalex_sayisi": oa_count,
            "literatur_pubmed_sayisi": pm_count,
            "oruntu_sayisi": len(oruntuler),
            "politika_taranan_universite_sayisi": audited_inst_count,
            "saha_kayit_sayisi": len(saha_calismalari),
            "saha_rapor_sayisi": saha_rapor_sayisi,
            "universite_envanter_sayisi": len(inst_rows),
            "universite_kamu_payi": 6.85,
            "veri_seti_sayisi": 8,
            "zaman_serisi_sayisi": zs_count,
        },
        "resmi_seriler": resmi_seriler,
        "risk_ozeti": {k: risk_ozeti.get(k, 0) for k in RISK_ORDER},
        "saha_calismalari": saha_calismalari,
    }


def _load_dilekce_module() -> Any:
    module_name = "_akademik_ayna_dilekce_uretici"
    spec = importlib.util.spec_from_file_location(module_name, DILEKCE_PY)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Modul yuklenemedi: {DILEKCE_PY}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(module_name, None)
    return module


def _parse_iletisim_templates(md_path: Path) -> list[dict[str, Any]]:
    text = md_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    section_re = re.compile(
        r"(?ms)^##\s+(\d+)\.\s+(.+?)\n(.*?)(?=^##\s+|\Z)"
    )
    fence_re = re.compile(r"```text\n(.*?)\n```", re.DOTALL)
    purpose_re = re.compile(r"(?m)^\*Kullanım amacı:\*\s*(.+?)\s*$")
    subhead_re = re.compile(r"(?m)^###\s+(.+?)\s*$")

    items: list[dict[str, Any]] = []
    for match in section_re.finditer(text):
        tpl_id = int(match.group(1))
        title = match.group(2).strip()
        chunk = match.group(3)

        purpose_match = purpose_re.search(chunk)
        purpose = purpose_match.group(1).strip() if purpose_match else ""

        variants: list[dict[str, str]] = []
        fence_matches = list(fence_re.finditer(chunk))
        subhead_matches = list(subhead_re.finditer(chunk))

        if len(fence_matches) > 1 and len(subhead_matches) == len(fence_matches):
            for sh, fm in zip(subhead_matches, fence_matches):
                variants.append(
                    {
                        "label": sh.group(1).strip(),
                        "body": fm.group(1).strip("\n"),
                    }
                )
            body = "\n\n---\n\n".join(
                f"### {v['label']}\n\n{v['body']}" for v in variants
            )
        elif fence_matches:
            for idx, fm in enumerate(fence_matches, start=1):
                variants.append(
                    {
                        "label": f"Varyant #{idx}" if len(fence_matches) > 1 else "Varsayılan",
                        "body": fm.group(1).strip("\n"),
                    }
                )
            body = (
                variants[0]["body"]
                if len(variants) == 1
                else "\n\n---\n\n".join(v["body"] for v in variants)
            )
        else:
            body = ""

        items.append(
            {
                "body": body,
                "id": tpl_id,
                "purpose": purpose,
                "title": title,
                "variants": variants,
            }
        )

    return items


def build_templates_payload() -> dict[str, Any]:
    dilekce_mod = _load_dilekce_module()
    dilekceler: list[dict[str, Any]] = []
    for tpl in dilekce_mod.TEMPLATES:
        dilekceler.append(
            {
                "body": tpl.body,
                "deadline_note": tpl.deadline_note,
                "fields": [
                    {
                        "hint": f.hint,
                        "key": f.key,
                        "label": f.label,
                        "sample": f.sample,
                    }
                    for f in tpl.fields
                ],
                "id": tpl.id,
                "legislation": tpl.legislation,
                "specific_note": tpl.specific_note,
                "title": tpl.title,
            }
        )

    iletisim = _parse_iletisim_templates(ILETISIM_MD)

    if len(dilekceler) != 14:
        raise ValueError(f"Beklenen 14 dilekce sablonu, bulunan: {len(dilekceler)}")
    if len(iletisim) != 12:
        raise ValueError(f"Beklenen 12 iletisim sablonu, bulunan: {len(iletisim)}")

    ornek_iklim_csv = ORNEK_IKLIM_CSV.read_text(encoding="utf-8").replace("\r\n", "\n")
    ornek_seffaflik_json = json.loads(
        ORNEK_SEFFAFLIK_JSON.read_text(encoding="utf-8")
    )

    return {
        "dilekceler": dilekceler,
        "disclaimer_header": dilekce_mod.DISCLAIMER_HEADER,
        "iletisim": iletisim,
        "meta": {
            "dilekce_sayisi": len(dilekceler),
            "iletisim_sayisi": len(iletisim),
            "kaynaklar": [
                DILEKCE_PY.relative_to(ROOT).as_posix(),
                ILETISIM_MD.relative_to(ROOT).as_posix(),
                ORNEK_IKLIM_CSV.relative_to(ROOT).as_posix(),
                ORNEK_SEFFAFLIK_JSON.relative_to(ROOT).as_posix(),
            ],
            "surum": "v6.1",
        },
        "ornek_iklim_csv": ornek_iklim_csv,
        "ornek_seffaflik_json": ornek_seffaflik_json,
    }


def _to_int(raw: str, default: int = 0) -> int:
    try:
        return int(str(raw).strip())
    except (TypeError, ValueError):
        return default


def _to_float(raw: str, default: float = 0.0) -> float:
    try:
        return float(str(raw).strip())
    except (TypeError, ValueError):
        return default


def build_observatory_payload() -> dict[str, Any]:
    cekim_meta: dict[str, Any] = {}
    if CEKIM_OZETI_JSON.exists():
        cekim_meta = json.loads(CEKIM_OZETI_JSON.read_text(encoding="utf-8"))

    trend = [
        {
            "kuresel_akademik_mobbing": _to_int(r["kuresel_akademik_mobbing"]),
            "tip_egitimi_zorbalik": _to_int(r["tip_egitimi_zorbalik"]),
            "turkiye_akademik_mobbing": _to_int(r["turkiye_akademik_mobbing"]),
            "turkiye_mobbing_genel": _to_int(r["turkiye_mobbing_genel"]),
            "yil": _to_int(r["yil"]),
        }
        for r in _read_csv_rows(TREND_CSV)
    ]

    openalex = [
        {
            "acik_erisim": r["acik_erisim"].strip() == "evet",
            "atif_sayisi": _to_int(r["atif_sayisi"]),
            "baslik": r["baslik"].strip(),
            "birincil_konu": r["birincil_konu"].strip(),
            "dergi_veya_kaynak": r["dergi_veya_kaynak"].strip(),
            "dil": r["dil"].strip(),
            "doi": r["doi"].strip(),
            "kategori": r["kategori"].strip(),
            "openalex_id": r["openalex_id"].strip(),
            "tur": r["tur"].strip(),
            "ulke_kodlari": r["ulke_kodlari"].strip(),
            "yil": _to_int(r["yil"]),
        }
        for r in _read_csv_rows(OPENALEX_CSV)
    ]

    pubmed = [
        {
            "acik_erisim": r["acik_erisim"].strip() == "evet",
            "atif_sayisi": _to_int(r["atif_sayisi"]),
            "baslik": r["baslik"].strip(),
            "dergi": r["dergi"].strip(),
            "doi": r["doi"].strip(),
            "kapsam": r["kapsam"].strip(),
            "pmcid": r["pmcid"].strip(),
            "pmid": r["pmid"].strip(),
            "yil": _to_int(r["yil"]),
        }
        for r in _read_csv_rows(PUBMED_CSV)
    ]

    universiteler = [
        {
            "alan_adi": r["alan_adi"].strip(),
            "atif_sayisi": _to_int(r["atif_sayisi"]),
            "denetim_durumu": r["denetim_durumu"].strip(),
            "kurum_adi": r["kurum_adi"].strip(),
            "kurum_turu": r["kurum_turu"].strip(),
            "openalex_kurum_id": r["openalex_kurum_id"].strip(),
            "politika_birim_adi": r["politika_birim_adi"].strip(),
            "politika_duzeyi": r["politika_duzeyi"].strip(),
            "ror_id": r["ror_id"].strip(),
            "sehir": r["sehir"].strip(),
            "yayin_sayisi": _to_int(r["yayin_sayisi"]),
        }
        for r in _read_csv_rows(INSTITUTIONS_CSV)
    ]

    ictihatlar = [
        {
            "esas_veya_basvuru_no": r["esas_veya_basvuru_no"].strip(),
            "ilgili_mevzuat": r["ilgili_mevzuat"].strip(),
            "karar_id": r["karar_id"].strip(),
            "karar_no": r["karar_no"].strip(),
            "karar_tarihi": r["karar_tarihi"].strip(),
            "kaynak_rapor": r["kaynak_rapor"].strip(),
            "merci": r["merci"].strip(),
            "merci_grubu": r["merci_grubu"].strip(),
            "sektor_veya_baglam": r["sektor_veya_baglam"].strip(),
            "sonuc_kategorisi": r["sonuc_kategorisi"].strip(),
            "sonuc_ozeti": r["sonuc_ozeti"].strip(),
            "temel_ilke": r["temel_ilke"].strip(),
            "yil": _to_int(r["yil"]),
        }
        for r in _read_csv_rows(ICTIHAT_CSV)
    ]

    zaman_serisi = [
        {
            "aciklama": r["aciklama"].strip(),
            "birim": r["birim"].strip(),
            "deger": _to_float(r["deger"]),
            "donem": r["donem"].strip(),
            "kaynak_rapor": r["kaynak_rapor"].strip(),
            "kurum": r["kurum"].strip(),
            "metrik_kodu": r["metrik_kodu"].strip(),
            "seri_id": r["seri_id"].strip(),
            "yil": _to_int(r["yil"]),
        }
        for r in _read_csv_rows(ZAMAN_SERISI_CSV)
    ]

    uni_seviye = Counter(u["politika_duzeyi"] for u in universiteler)
    audited = [u for u in universiteler if u["denetim_durumu"] == "dogrulandi_edu_tr"]
    audited_tur = Counter(u["kurum_turu"] for u in audited)
    ictihat_merci = Counter(i["merci_grubu"] for i in ictihatlar)
    ictihat_sonuc = Counter(i["sonuc_kategorisi"] for i in ictihatlar)
    oa_kat = Counter(o["kategori"] for o in openalex)
    oa_open_count = sum(1 for o in openalex if o["acik_erisim"])

    return {
        "ictihat_ozet": {
            "merci_dagilimi": dict(sorted(ictihat_merci.items())),
            "sonuc_dagilimi": dict(sorted(ictihat_sonuc.items())),
        },
        "ictihatlar": ictihatlar,
        "meta": {
            "cekim_tarihi": str(cekim_meta.get("cekim_tarihi", "2026-12-23")),
            "derleme_tarihi": "2026-12-25",
            "ictihat_sayisi": len(ictihatlar),
            "kaynak_apiler": cekim_meta.get("kaynak_apiler", []),
            "openalex_acik_erisim_sayisi": oa_open_count,
            "openalex_kategori_dagilimi": dict(sorted(oa_kat.items())),
            "openalex_sayisi": len(openalex),
            "politika_dogrulanan_sayisi": len(audited),
            "pubmed_sayisi": len(pubmed),
            "surum": "v6.1",
            "trend_satir_sayisi": len(trend),
            "universite_sayisi": len(universiteler),
            "zaman_serisi_sayisi": len(zaman_serisi),
        },
        "openalex": openalex,
        "pubmed": pubmed,
        "trend": trend,
        "universite_ozet": {
            "dogrulanan_kurum_turu": dict(sorted(audited_tur.items())),
            "politika_duzeyi": dict(sorted(uni_seviye.items())),
        },
        "universiteler": universiteler,
        "zaman_serisi": zaman_serisi,
    }


def render_gozlemevi_verisi_js(payload: dict[str, Any]) -> bytes:
    json_str = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    content = (
        "/* Otomatik uretilmis dosya - elle duzenlemeyin.\n"
        " * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py\n"
        " */\n"
        f"window.AKADEMIK_AYNA_GOZLEMEVI = {json_str};\n"
    )
    return content.replace("\r\n", "\n").encode("utf-8")


def _normalize_lf_bytes(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def _bytes_equal(path: Path, actual: bytes, expected: bytes) -> bool:
    if path.suffix.lower() in TEXT_CHECK_EXTS:
        return _normalize_lf_bytes(actual) == _normalize_lf_bytes(expected)
    return actual == expected


def render_data_js(payload: dict[str, Any]) -> bytes:
    json_str = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    content = (
        "/* Otomatik uretilmis dosya - elle duzenlemeyin.\n"
        " * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py\n"
        " */\n"
        f"window.AKADEMIK_AYNA_DATA = {json_str};\n"
    )
    return content.replace("\r\n", "\n").encode("utf-8")


def render_sablon_verisi_js(payload: dict[str, Any]) -> bytes:
    json_str = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True)
    content = (
        "/* Otomatik uretilmis dosya - elle duzenlemeyin.\n"
        " * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py\n"
        " */\n"
        f"window.AKADEMIK_AYNA_SABLONLAR = {json_str};\n"
    )
    return content.replace("\r\n", "\n").encode("utf-8")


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

    templates_payload = build_templates_payload()
    expected_sablon_js = render_sablon_verisi_js(templates_payload)

    observatory_payload = build_observatory_payload()
    expected_gozlemevi_js = render_gozlemevi_verisi_js(observatory_payload)

    copy_pairs: list[tuple[Path, Path]] = [(TOOL_SRC, TOOL_DST)]
    for name in ASSET_FILES:
        copy_pairs.append((ROOT / "gorseller" / name, ASSETS_DIR / name))

    if args.check:
        errors: list[str] = []
        generated_checks = (
            (DATA_JS, expected_data_js),
            (SABLON_JS, expected_sablon_js),
            (GOZLEMEVI_JS, expected_gozlemevi_js),
        )
        for target_path, expected_bytes in generated_checks:
            rel_target = target_path.relative_to(ROOT).as_posix()
            if not target_path.exists():
                errors.append(f"[EKSIK] {rel_target}")
            elif not _bytes_equal(target_path, target_path.read_bytes(), expected_bytes):
                errors.append(f"[GUNCEL-DEGIL] {rel_target} yeniden uretilmeli")
            else:
                print(f"[TAMAM] {rel_target}")

        for src, dst in copy_pairs:
            rel_dst = dst.relative_to(ROOT).as_posix()
            if not src.exists():
                errors.append(f"[KAYNAK-EKSIK] {src.relative_to(ROOT).as_posix()}")
            elif not dst.exists():
                errors.append(f"[EKSIK] {rel_dst}")
            elif not _bytes_equal(dst, dst.read_bytes(), src.read_bytes()):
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

    SABLON_JS.write_bytes(expected_sablon_js)
    print(f"[YAZILDI] {SABLON_JS.relative_to(ROOT).as_posix()} ({len(expected_sablon_js)} bayt)")

    GOZLEMEVI_JS.write_bytes(expected_gozlemevi_js)
    print(f"[YAZILDI] {GOZLEMEVI_JS.relative_to(ROOT).as_posix()} ({len(expected_gozlemevi_js)} bayt)")

    for src, dst in copy_pairs:
        if not src.exists():
            print(f"[HATA] Kaynak bulunamadi: {src}", file=sys.stderr)
            return 1
        shutil.copyfile(src, dst)
        print(f"[KOPYALANDI] {dst.relative_to(ROOT).as_posix()} ({dst.stat().st_size} bayt)")

    kpi = payload["ozet_kpi"]
    tmeta = templates_payload["meta"]
    print("-" * 55)
    print(
        f"Senkronizasyon tamamlandi: {kpi['oruntu_sayisi']} oruntu, "
        f"{kpi['saha_kayit_sayisi']} saha kaydi, "
        f"{kpi['arastirma_rapor_sayisi']} arastirma + {kpi['saha_rapor_sayisi']} istihbarat raporu, "
        f"{tmeta['dilekce_sayisi']} dilekce + {tmeta['iletisim_sayisi']} iletisim sablonu."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
