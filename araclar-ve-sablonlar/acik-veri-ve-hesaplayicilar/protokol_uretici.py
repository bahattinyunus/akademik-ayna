#!/usr/bin/env python3
"""
akademik-ayna — Önleyici Protokol, CRediT/ICMJE ve Yönerge Üretici CLI (MIT Lisansı).

Sıfır dış bağımlılıkla (yalnızca Python 3.10+ standart kütüphanesi) çalışır.
Hiçbir ağ çağrısı, telemetri veya dış veri aktarımı yapmaz.

Desteklenen protokol türleri (`--type`):
1. credit    : ANSI/NISO Z39.104-2022 CRediT (14 rol) + ICMJE 4/4 yazarlık matrisi,
               TR/EN Author Statement ve otomatik etik (hediye/hayalet yazarlık) denetimi.
2. mutabakat : AAMC uyarlamalı Danışman–Öğrenci Çalışma Mutabakatı taslağı ve
               0–100 yapısal güvenlik skoru.
3. yonerge   : Devlet (2547/657) veya Vakıf (2547/4857/TBK m. 417) üniversitesi için
               seçilebilir koruyucu modüllü Ombudsmanlık Yönerge çerçevesi.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

CREDIT_ROLES: tuple[tuple[str, str, str], ...] = (
    ("R01", "Conceptualization", "Kavramsallaştırma"),
    ("R02", "Data curation", "Veri Derleme"),
    ("R03", "Formal analysis", "Biçimsel Analiz"),
    ("R04", "Funding acquisition", "Fon Sağlama"),
    ("R05", "Investigation", "Araştırma / Veri Toplama"),
    ("R06", "Methodology", "Metodoloji"),
    ("R07", "Project administration", "Proje Yönetimi"),
    ("R08", "Resources", "Kaynaklar"),
    ("R09", "Software", "Yazılım"),
    ("R10", "Supervision", "Danışmanlık / Denetim"),
    ("R11", "Validation", "Doğrulama"),
    ("R12", "Visualization", "Görselleştirme"),
    ("R13", "Writing – original draft", "Yazım – İlk Taslak"),
    ("R14", "Writing – review & editing", "Yazım – Gözden Geçirme"),
)

CORE_SUBSTANTIVE_ROLES = {"R03", "R05", "R06", "R09", "R13"}
NON_AUTHORSHIP_ALONE_ROLES = {"R04", "R08"}
VALID_INTENSITIES = {"L", "E", "S", "-", ""}
INTENSITY_LABELS_TR = {"L": "Birincil", "E": "Eşit", "S": "Destekleyici"}
INTENSITY_LABELS_EN = {"L": "lead", "E": "equal", "S": "supporting"}

YOGERGE_MODULES: dict[str, dict[str, str]] = {
    "misilleme_kalkan": {
        "baslik": "Misilleme Karşıtı Koruyucu Dondurma (Standstill) ve 30/60/180 Gün İzleme",
        "madde": (
            "İyi niyetli başvuru, bildirim veya tanıklık sonrasında başvuru sahibi hakkında "
            "alınacak not, jüri, görevlendirme, sözleşme veya erişim değişikliği kararları "
            "inceleme tamamlanana kadar geçici olarak dondurulur (standstill). Dosya kapanışını "
            "izleyen 30., 60. ve 180. günlerde yapılandırılmış misilleme kontrolü yapılır."
        ),
    },
    "staj_ikili_kanal": {
        "baslik": "Staj, Klinik Rotasyon ve Saha Uygulamaları İkili Başvuru Kanalı",
        "madde": (
            "Üniversite dışı staj, klinik rotasyon, öğretmenlik uygulaması ve saha çalışmalarında "
            "öğrenci ve uzmanlık öğrencileri hem ev sahibi kuruma hem de üniversite koordinatörlüğüne "
            "eş zamanlı bildirim yapabilir. 3308, 5510 m. 5/b ve 6331 sayılı Kanunlar çerçevesinde "
            "dönem/kredi kaybı yaratmayan misillemesiz rotasyon değişikliği hakkı tanınır."
        ),
    },
    "dijital_baglantiyi_kesme": {
        "baslik": "Bağlantıyı Kesme Hakkı, Dijital Gözetim Sınırları ve AI Detector İtiraz Güvencesi",
        "madde": (
            "Acil klinik/güvenlik nöbetleri ve önceden yazılı onaylı kritik tarihler dışında "
            "mesai dışı saatlerde, hafta sonu ve resmî tatillerde anlık dijital yanıt zorunluluğu "
            "aranamaz. Olasılıksal yapay zekâ tespit aracı (AI detector) skorları tek başına "
            "disiplin veya not sıfırlama gerekçesi yapılamaz; sürüm geçmişi ve canlı doğrulama hakkı korunur."
        ),
    },
    "es_danismanlik": {
        "baslik": "Eş-Danışmanlık, İkinci Okuyucu ve Sürtünmesiz Danışman Değişikliği",
        "madde": (
            "Tekelci bağımlılığı azaltmak amacıyla lisansüstü programlarda eş-danışmanlık veya "
            "bağımsız ikinci okuyucu teşvik edilir. Tez danışmanı değişikliği talepleri, üretilen "
            "özgün veri, kod ve akademik hakların korunması ilkesiyle en geç 15 iş günü içinde değerlendirilir."
        ),
    },
}

SAMPLE_CREDIT: dict[str, Any] = {
    "proje_adi": "[Örnek Proje / Makale Başlığı]",
    "fon_kodu": "[TÜBİTAK / BAP / Öz Kaynak]",
    "katilimcilar": [
        {
            "ad": "[Araştırmacı A]",
            "statu": "Doktora Öğrencisi / Bursiyer",
            "yazar": True,
            "icmje_4_4": True,
            "roller": {
                "R01": "S",
                "R02": "L",
                "R03": "L",
                "R05": "L",
                "R06": "E",
                "R09": "L",
                "R11": "E",
                "R12": "L",
                "R13": "L",
                "R14": "E",
            },
        },
        {
            "ad": "[Araştırmacı B]",
            "statu": "Danışman / Yürütücü",
            "yazar": True,
            "icmje_4_4": True,
            "roller": {
                "R01": "L",
                "R04": "L",
                "R06": "E",
                "R07": "L",
                "R08": "L",
                "R10": "L",
                "R11": "S",
                "R13": "S",
                "R14": "L",
            },
        },
        {
            "ad": "[Destek Personeli C]",
            "statu": "Teknik Destek",
            "yazar": False,
            "icmje_4_4": False,
            "roller": {"R08": "S"},
        },
    ],
}

SAMPLE_MUTABAKAT: dict[str, Any] = {
    "universite": "[Üniversite Adı]",
    "enstitu_program": "[Enstitü / Anabilim Dalı]",
    "ogrenci_statu": "Tezli Yüksek Lisans / Doktora",
    "gorusme_sikligi": "İki haftada 1 (45 dk)",
    "tutanak_is_gunu": 2,
    "eposta_sla_is_gunu": 3,
    "taslak_sla_is_gunu": 12,
    "es_danisman_var": True,
    "baglantiyi_kesme_siniri": True,
    "haftalik_saat_siniri": 40,
    "yillik_izin_is_gunu": 20,
    "gozden_gecirme_takvimi": True,
    "acik_credit_protokolu": True,
    "kilometre_taslari": [
        "1. Dönem: Literatür sentezi ve tez önerisi taslağı",
        "2. Dönem: Pilot veri/deney altyapısı ve etik kurul onayı",
        "3. Dönem: Ana analiz ve tekrarlanabilir kod/taslak v1",
        "4. Dönem: İkinci okuyucu ön incelemesi ve tez savunma hazırlığı",
    ],
}

SAMPLE_YONERGE: dict[str, Any] = {
    "kurum_turu": "devlet",
    "universite_adi": "[Üniversite Adı]",
    "ofis_adi": "Kampüs Ombudsmanlık ve Psikolojik Taciz Önleme Ofisi",
    "k_anonimlik_esigi": 10,
    "ilk_yanit_is_gunu": 3,
    "arabuluculuk_hedef_gun": 15,
    "izleme_gunleri": [30, 60, 180],
    "moduller": [
        "misilleme_kalkan",
        "staj_ikili_kanal",
        "dijital_baglantiyi_kesme",
        "es_danismanlik",
    ],
}


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr, sys.stdin):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def analyze_credit(data: dict[str, Any]) -> dict[str, Any]:
    participants_raw = data.get("katilimcilar", [])
    if not isinstance(participants_raw, list) or not participants_raw:
        raise ValueError("CRediT verisinde boş olmayan 'katilimcilar' listesi gereklidir.")

    role_codes = {code for code, _, _ in CREDIT_ROLES}
    role_en_map = {code: en for code, en, _ in CREDIT_ROLES}
    role_tr_map = {code: tr for code, _, tr in CREDIT_ROLES}

    analyzed: list[dict[str, Any]] = []
    warnings: list[dict[str, str]] = []
    statements_en: list[str] = []
    statements_tr: list[str] = []
    acknowledgements: list[str] = []

    for idx, p in enumerate(participants_raw, start=1):
        name = str(p.get("ad", f"[Katılımcı {idx}]")).strip() or f"[Katılımcı {idx}]"
        status = str(p.get("statu", "Belirtilmedi")).strip()
        is_author = bool(p.get("yazar", False))
        icmje_ok = bool(p.get("icmje_4_4", False))
        roles_in = p.get("roller", {}) or {}

        normalized_roles: dict[str, str] = {}
        counts = {"L": 0, "E": 0, "S": 0}
        for code, _, _ in CREDIT_ROLES:
            val = str(roles_in.get(code, "")).strip().upper()
            if val not in VALID_INTENSITIES:
                raise ValueError(f"{name} için geçersiz rol yoğunluğu ({code}={val!r}); L/E/S/- bekleniyor.")
            if val in counts:
                normalized_roles[code] = val
                counts[val] += 1

        active_codes = set(normalized_roles.keys())
        core_le = [c for c in sorted(active_codes & CORE_SUBSTANTIVE_ROLES) if normalized_roles[c] in ("L", "E")]

        # Etik denetim kuralları (OA-06 / AA-03)
        if is_author and not icmje_ok:
            warnings.append(
                {
                    "kod": "HEDIYE_YAZARLIK_ICMJE",
                    "seviye": "kritik",
                    "kisi": name,
                    "mesaj": f"{name} yazar olarak işaretlenmiş ancak ICMJE 4/4 ölçütünü karşılamıyor (hediye/onursal yazarlık riski).",
                }
            )
        if is_author and active_codes and active_codes.issubset(NON_AUTHORSHIP_ALONE_ROLES):
            warnings.append(
                {
                    "kod": "HEDIYE_YAZARLIK_FON_KAYNAK",
                    "seviye": "kritik",
                    "kisi": name,
                    "mesaj": f"{name} yalnızca R04 (Funding) ve/veya R08 (Resources) rolüne sahip; tek başına yazarlık hakkı doğurmaz.",
                }
            )
        if is_author and not active_codes:
            warnings.append(
                {
                    "kod": "ROL_EKSIK",
                    "seviye": "uyari",
                    "kisi": name,
                    "mesaj": f"{name} yazar olarak işaretlenmiş ancak atanmış hiçbir CRediT rolü yok.",
                }
            )
        if not is_author and len(core_le) >= 2:
            warnings.append(
                {
                    "kod": "HAYALET_YAZARLIK_RISKI",
                    "seviye": "kritik",
                    "kisi": name,
                    "mesaj": (
                        f"{name} yazar dışı bırakılmış ancak çekirdek bilimsel rollerden "
                        f"{len(core_le)} tanesinde ({', '.join(core_le)}) L/E katkısı var (hayalet yazarlık riski)."
                    ),
                }
            )

        if active_codes:
            en_parts = [
                f"{role_en_map[c]} ({INTENSITY_LABELS_EN[normalized_roles[c]]})"
                for c, _, _ in CREDIT_ROLES
                if c in normalized_roles
            ]
            tr_parts = [
                f"{role_tr_map[c]} ({INTENSITY_LABELS_TR[normalized_roles[c]]})"
                for c, _, _ in CREDIT_ROLES
                if c in normalized_roles
            ]
            if is_author:
                statements_en.append(f"**{name}**: {', '.join(en_parts)}.")
                statements_tr.append(f"**{name}**: {', '.join(tr_parts)}.")
            else:
                acknowledgements.append(f"{name} ({', '.join(tr_parts)})")
        elif not is_author:
            acknowledgements.append(name)

        # Basit kontrol: yalnızca bilinen kodlar kabul edilsin
        unknown = set(roles_in.keys()) - role_codes
        if unknown:
            warnings.append(
                {
                    "kod": "BILINMEYEN_ROL",
                    "seviye": "uyari",
                    "kisi": name,
                    "mesaj": f"Tanınmayan rol kodu yok sayıldı: {', '.join(sorted(unknown))}",
                }
            )

        analyzed.append(
            {
                "ad": name,
                "statu": status,
                "yazar": is_author,
                "icmje_4_4": icmje_ok,
                "roller": normalized_roles,
                "ozet_sayim": counts,
                "toplam_rol": sum(counts.values()),
                "cekirdek_le_roller": core_le,
            }
        )

    critical_count = sum(1 for w in warnings if w["seviye"] == "kritik")
    return {
        "tur": "credit",
        "proje_adi": str(data.get("proje_adi", "[Proje Adı]")),
        "fon_kodu": str(data.get("fon_kodu", "[Fon Kodu]")),
        "katilimcilar": analyzed,
        "yazar_sayisi": sum(1 for p in analyzed if p["yazar"]),
        "uyarilar": warnings,
        "kritik_uyari_sayisi": critical_count,
        "etik_durum": "UYGUN" if critical_count == 0 else "RISK_TESPIT_EDILDI",
        "statement_tr": " ".join(statements_tr),
        "statement_en": " ".join(statements_en),
        "tesekkur_listesi": acknowledgements,
    }


def render_credit_markdown(res: dict[str, Any]) -> str:
    lines = [
        f"# CRediT (14 Rol) ve ICMJE Yazarlık Matrisi — {res['proje_adi']}",
        "",
        f"> **Fon / Kod:** {res['fon_kodu']} · **Yazar Sayısı:** {res['yazar_sayisi']} · **Etik Denetim Durumu:** `{res['etik_durum']}`",
        "> *Not: Bu çıktı ANSI/NISO Z39.104-2022 CRediT ve ICMJE ölçütlerine dayalı önleyici çalışma protokolüdür; gerçek PII içermez.*",
        "",
        "## Katkı Matrisi (`L` = Birincil, `E` = Eşit, `S` = Destekleyici)",
        "",
    ]
    header_roles = " | ".join(code for code, _, _ in CREDIT_ROLES)
    sep_roles = " | ".join(":-:" for _ in CREDIT_ROLES)
    lines.append(f"| Katılımcı | Statü | {header_roles} | ICMJE | Rol |")
    lines.append(f"| :--- | :--- | {sep_roles} | :-: | :--- |")
    for p in res["katilimcilar"]:
        cells = " | ".join(p["roller"].get(code, "–") for code, _, _ in CREDIT_ROLES)
        icmje = "4/4" if p["icmje_4_4"] else "Hayır"
        role_lbl = "Yazar" if p["yazar"] else "Teşekkür"
        lines.append(f"| {p['ad']} | {p['statu']} | {cells} | {icmje} | {role_lbl} |")

    lines.extend(["", "## Otomatik Etik Denetim Bulguları", ""])
    if not res["uyarilar"]:
        lines.append("- Kritik etik uyarı tespit edilmedi (hediye/hayalet yazarlık sinyali yok).")
    else:
        for w in res["uyarilar"]:
            lines.append(f"- **[{w['seviye'].upper()}] `{w['kod']}`:** {w['mesaj']}")

    lines.extend(
        [
            "",
            "## Türkçe Katkı Beyanı (TR CRediT Statement)",
            "",
            res["statement_tr"] or "_Yazar rolü atanmamış._",
            "",
            "## İngilizce Katkı Beyanı (EN CRediT Author Statement)",
            "",
            res["statement_en"] or "_No author roles assigned._",
        ]
    )
    if res["tesekkur_listesi"]:
        lines.extend(["", "**Teşekkür (Acknowledgements):** " + "; ".join(res["tesekkur_listesi"]) + "."])
    return "\n".join(lines) + "\n"


def analyze_mutabakat(data: dict[str, Any]) -> dict[str, Any]:
    score = 0
    checks: list[dict[str, Any]] = []

    def add_check(name: str, passed: bool, pts: int, advice: str) -> None:
        nonlocal score
        if passed:
            score += pts
        checks.append({"kontrol": name, "gecti": passed, "puan": pts if passed else 0, "max_puan": pts, "oneri": advice})

    tutanak_gun = int(data.get("tutanak_is_gunu", 99))
    eposta_sla = int(data.get("eposta_sla_is_gunu", 99))
    taslak_sla = int(data.get("taslak_sla_is_gunu", 99))
    saat = int(data.get("haftalik_saat_siniri", 99))
    izin = int(data.get("yillik_izin_is_gunu", 0))

    add_check("Eş-danışman / bağımsız ikinci okuyucu tanımlı", bool(data.get("es_danisman_var", False)), 20, "Tekelci bağımlılığı azaltmak için eş-danışman veya ikinci okuyucu ekleyin.")
    add_check("Görüşme sonrası yazılı tutanak (≤ 3 iş günü)", tutanak_gun <= 3, 15, "Görüşme özetini en geç 2–3 iş günü içinde e-posta ile tutanaklaştırın.")
    add_check("Olağan e-posta SLA (≤ 5 iş günü)", eposta_sla <= 5, 10, "Olağan yazışma geri dönüş hedefini 2–5 iş günü bandına sabitleyin.")
    add_check("Tez/makale taslak SLA (≤ 15 iş günü)", taslak_sla <= 15, 15, "Taslak inceleme süresini 10–15 iş günü ile sınırlayın; gecikmede eş-danışman bilgilendirilsin.")
    add_check("Mesai dışı bağlantıyı kesme sınırı tanımlı", bool(data.get("baglantiyi_kesme_siniri", False)), 15, "Hafta sonu, gece ve resmî tatillerde anlık yanıt beklenmeyeceğini yazın.")
    add_check("Haftalık çalışma yükü sınırı (≤ 45 saat)", saat <= 45, 10, "Aşırı çalışma/angaryayı önlemek için haftalık ortalama çalışma sınırını belirtin.")
    add_check("Yıllık dinlenme izni planı (≥ 10 iş günü)", izin >= 10, 5, "İzin ve sağlık/sınav hazırlık dönemlerini mutabakata ekleyin.")
    add_check("Yıllık gözden geçirme tarihi ve CRediT/ICMJE bağı", bool(data.get("gozden_gecirme_takvimi", False)) and bool(data.get("acik_credit_protokolu", False)), 10, "Mutabakata yıllık güncelleme tarihi ve proje başı CRediT matrisi ekleyin.")

    level = "Güçlü" if score >= 80 else ("Orta / Geliştirilebilir" if score >= 55 else "Yüksek Risk")
    return {
        "tur": "mutabakat",
        "universite": str(data.get("universite", "[Üniversite Adı]")),
        "enstitu_program": str(data.get("enstitu_program", "[Enstitü / Program]")),
        "ogrenci_statu": str(data.get("ogrenci_statu", "Lisansüstü Öğrenci")),
        "gorusme_sikligi": str(data.get("gorusme_sikligi", "İki haftada 1")),
        "tutanak_is_gunu": tutanak_gun,
        "eposta_sla_is_gunu": eposta_sla,
        "taslak_sla_is_gunu": taslak_sla,
        "haftalik_saat_siniri": saat,
        "yillik_izin_is_gunu": izin,
        "kilometre_taslari": list(data.get("kilometre_taslari", [])),
        "guvenlik_skoru": score,
        "guvenlik_duzeyi": level,
        "kontroller": checks,
    }


def render_mutabakat_markdown(res: dict[str, Any]) -> str:
    lines = [
        f"# Danışman–Öğrenci Çalışma Mutabakatı — {res['universite']}",
        "",
        f"> **Program:** {res['enstitu_program']} · **Statü:** {res['ogrenci_statu']} · **Yapısal Güvenlik Skoru:** `{res['guvenlik_skoru']}/100 ({res['guvenlik_duzeyi']})`",
        "> *Not: Bu metin AAMC uyarlamalı önleyici mutabakat taslağıdır; bağlayıcı hukuki görüş yerine geçmez.*",
        "",
        "## Çalışma ve SLA Parametreleri",
        "",
        f"- **Görüşme Sıklığı:** {res['gorusme_sikligi']}",
        f"- **Yazılı Tutanak Süresi:** En geç **{res['tutanak_is_gunu']} iş günü**",
        f"- **Olağan E-posta Geri Dönüş SLA:** En geç **{res['eposta_sla_is_gunu']} iş günü**",
        f"- **Taslak/Bölüm Geri Dönüş SLA:** En geç **{res['taslak_sla_is_gunu']} iş günü**",
        f"- **Haftalık Ortalama Çalışma Sınırı:** **{res['haftalik_saat_siniri']} saat**",
        f"- **Planlı Yıllık Dinlenme İzni:** **{res['yillik_izin_is_gunu']} iş günü**",
        "",
        "## Dönemlik Kilometre Taşları",
        "",
    ]
    for item in res["kilometre_taslari"]:
        lines.append(f"- {item}")
    lines.extend(["", "## Yapısal Güvenlik Kontrol Listesi", ""])
    for chk in res["kontroller"]:
        mark = "x" if chk["gecti"] else " "
        extra = "" if chk["gecti"] else f" — *Öneri:* {chk['oneri']}"
        lines.append(f"- [{mark}] {chk['kontrol']} (`{chk['puan']}/{chk['max_puan']}`){extra}")
    return "\n".join(lines) + "\n"


def analyze_yonerge(data: dict[str, Any]) -> dict[str, Any]:
    kurum_turu = str(data.get("kurum_turu", "devlet")).strip().lower()
    if kurum_turu not in {"devlet", "vakif"}:
        raise ValueError("kurum_turu 'devlet' veya 'vakif' olmalıdır.")

    selected = [str(m).strip() for m in data.get("moduller", []) if str(m).strip() in YOGERGE_MODULES]
    onay_mercii = "Üniversite Senatosu" if kurum_turu == "devlet" else "Mütevelli Heyeti (Senato ile eş güdümlü)"
    dayanak = (
        "2547 sayılı Yükseköğretim Kanunu (m. 14, 53, 54), 657 sayılı DMK (m. 21, 125), 2025/3 Cumhurbaşkanlığı Genelgesi, 6328 s. KDK, 6701 s. TİHEK, 6698 s. KVKK"
        if kurum_turu == "devlet"
        else "2547 sayılı Yükseköğretim Kanunu (m. 14, 53, 54), 4857 sayılı İş Kanunu, 6098 sayılı TBK m. 417, 2025/3 Cumhurbaşkanlığı Genelgesi, 6701 s. TİHEK, 6698 s. KVKK (Not: Vakıf üniversiteleri KDK kapsamı dışındadır)"
    )

    k_esik = max(10, int(data.get("k_anonimlik_esigi", 10)))
    return {
        "tur": "yonerge",
        "kurum_turu": kurum_turu,
        "universite_adi": str(data.get("universite_adi", "[Üniversite Adı]")),
        "ofis_adi": str(data.get("ofis_adi", "Kampüs Ombudsmanlık ve Psikolojik Taciz Önleme Ofisi")),
        "onay_mercii": onay_mercii,
        "dayanak": dayanak,
        "k_anonimlik_esigi": k_esik,
        "ilk_yanit_is_gunu": int(data.get("ilk_yanit_is_gunu", 3)),
        "arabuluculuk_hedef_gun": int(data.get("arabuluculuk_hedef_gun", 15)),
        "izleme_gunleri": list(data.get("izleme_gunleri", [30, 60, 180])),
        "secilen_moduller": [{"kod": m, **YOGERGE_MODULES[m]} for m in selected],
    }


def render_yonerge_markdown(res: dict[str, Any]) -> str:
    lines = [
        f"# {res['universite_adi']} — {res['ofis_adi']} Yönerge Taslağı",
        "",
        f"> **Kurum Türü:** `{res['kurum_turu']}` · **Onay Mercii:** {res['onay_mercii']}",
        "> *Hukuki Uyarı: Örnek Senato/Mütevelli taslağıdır; yürürlük öncesi Hukuk Müşavirliği onayı gerektirir.*",
        "",
        "## Temel Mevzuat Dayanağı",
        "",
        res["dayanak"],
        "",
        "## Operasyonel Güvenceler ve SLA",
        "",
        f"- **İlk Temas / Alındı Yanıtı:** En geç **{res['ilk_yanit_is_gunu']} iş günü**",
        f"- **Önleyici Arabuluculuk Hedefi:** En geç **{res['arabuluculuk_hedef_gun']} iş günü**",
        f"- **k-Anonimlik Raporlama Eşiği:** `k >= {res['k_anonimlik_esigi']}` (ikincil bastırma dahil)",
        f"- **Misilleme İzleme Noktaları:** {', '.join(str(g) for g in res['izleme_gunleri'])}. günler",
        "",
        "## Seçilen Koruyucu Ek Maddeler",
        "",
    ]
    if not res["secilen_moduller"]:
        lines.append("- Ek modül seçilmedi.")
    else:
        for i, mod in enumerate(res["secilen_moduller"], start=1):
            lines.append(f"### Ek Madde {i} — {mod['baslik']}")
            lines.append(mod["madde"])
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def list_types() -> str:
    return (
        "akademik-ayna — Önleyici Protokol Üretici CLI\n"
        + "=" * 60
        + "\n"
        "[credit]    ANSI/NISO Z39.104-2022 CRediT (14 rol) + ICMJE 4/4 matrisi ve etik denetim\n"
        "[mutabakat] AAMC uyarlamalı Danışman–Öğrenci Çalışma Mutabakatı ve güvenlik skoru\n"
        "[yonerge]   Devlet/Vakıf üniversitesi Ombudsmanlık Yönergesi ve koruyucu modüller\n"
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="akademik-ayna sıfır bağımlılıklı önleyici protokol, CRediT/ICMJE ve yönerge üretici."
    )
    parser.add_argument("--list", action="store_true", help="Desteklenen protokol türlerini listeler.")
    parser.add_argument("--type", choices=("credit", "mutabakat", "yonerge"), help="Üretilecek protokol türü.")
    src_group = parser.add_mutually_exclusive_group()
    src_group.add_argument("--sample", action="store_true", help="Anonim örnek verilerle üretim yapar.")
    src_group.add_argument("--json-input", type=Path, metavar="DOSYA", help="Yerel JSON giriş dosyasını kullanır.")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Çıktı biçimi.")
    parser.add_argument("--check-ethics", action="store_true", help="credit türünde kritik etik uyarı varsa çıkış kodu 1 döndürür.")
    parser.add_argument("--output", type=Path, metavar="DOSYA", help="Çıktıyı belirtilen UTF-8 dosyaya yazar.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)

    if args.list:
        print(list_types(), end="")
        return 0

    if not args.type:
        print("Hata: --list veya --type <credit|mutabakat|yonerge> belirtilmelidir.", file=sys.stderr)
        return 2

    try:
        if args.json_input is not None:
            data = json.loads(args.json_input.read_text(encoding="utf-8-sig"))
        elif args.sample:
            data = {
                "credit": SAMPLE_CREDIT,
                "mutabakat": SAMPLE_MUTABAKAT,
                "yonerge": SAMPLE_YONERGE,
            }[args.type]
        else:
            print("Hata: --sample veya --json-input <DOSYA> seçeneklerinden birini belirtin.", file=sys.stderr)
            return 2

        if args.type == "credit":
            result = analyze_credit(data)
            md_out = render_credit_markdown(result)
        elif args.type == "mutabakat":
            result = analyze_mutabakat(data)
            md_out = render_mutabakat_markdown(result)
        else:
            result = analyze_yonerge(data)
            md_out = render_yonerge_markdown(result)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Hata: {exc}", file=sys.stderr)
        return 1

    output_text = (
        json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.format == "json"
        else md_out
    )

    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output_text, encoding="utf-8")
        print(f"Protokol kaydedildi: {args.output}", file=sys.stderr)
    else:
        print(output_text, end="")

    if args.check_ethics and args.type == "credit" and result.get("kritik_uyari_sayisi", 0) > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
