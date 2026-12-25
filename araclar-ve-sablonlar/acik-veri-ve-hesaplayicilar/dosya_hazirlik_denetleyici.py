#!/usr/bin/env python3
"""
akademik-ayna — Başvuru Dosyası Hazırlık ve Otopsi Ön Denetleyici CLI (MIT Lisansı).

`saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md` bulgularına göre
yerel bir olay günlüğü JSON veya CSV dosyasını %100 çevrimdışı denetler:
1. Kronoloji ve süreklilik (tarih formatı, sıra, olay sayısı, gün aralığı)
2. Yazılı kanıt, EBYS/evrak kayıt izi ve tanık notu oranı
3. Kritik süre hatırlatmaları (İYUK 60 gün, KDK 6 ay, 4982 15 iş günü, 6701 30 gün)
4. Gizlilik/PII taraması (--anonymize-check) ve izinsiz kayıt uyarıları
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any

ALLOWED_EMAIL_DOMAINS = {
    "ornek.edu.tr",
    "example.com",
    "example.org",
    "example.net",
    "universite.edu.tr",
}

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+90[\s-]?)?0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)")
LANDLINE_RE = re.compile(r"(?<!\w)(?:\+90[\s-]?)?\(0?[234]\d{2}\)[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)")
TCKN_RE = re.compile(r"(?<!\d)([1-9]\d{10})(?!\d)")
UNLAWFUL_RECORDING_RE = re.compile(r"(gizli ses kayd|izinsiz kay[iı]t|izinsiz ekran g[oö]r[uü]nt)", re.IGNORECASE)

SAMPLE_EVENTS: list[dict[str, str]] = [
    {
        "tarih": "2026-09-10",
        "kanal": "Laboratuvar toplantısı",
        "ozet": "Yazılı çalışma planı dışı haftalık ek görev bildirildi.",
        "kanit": "Yazılı teyit e-postası #1 (kurumsal posta)",
        "ebys_no": "",
        "tanik": "Katılımcı A notu mevcut",
    },
    {
        "tarih": "2026-10-02",
        "kanal": "Kurumsal e-posta",
        "ozet": "İlan edilmemiş ölçüt gerekçesiyle taslak teslimi reddedildi.",
        "kanit": "E-posta zinciri ve zaman damgalı taslak v2",
        "ebys_no": "",
        "tanik": "",
    },
    {
        "tarih": "2026-10-20",
        "kanal": "Enstitü evrak kayıt",
        "ozet": "Yazılı gerekçe ve kapsam netleştirme dilekçesi verildi.",
        "kanit": "İmzalı dilekçe sureti",
        "ebys_no": "EBYS-2026-ORNEK-001",
        "tanik": "",
    },
    {
        "tarih": "2026-11-18",
        "kanal": "Birim içi yazı",
        "ozet": "30 günlük süreye rağmen gerekçeli yanıt verilmedi.",
        "kanit": "EBYS takip çıktısı ve 4982 bilgi edinme taslağı",
        "ebys_no": "EBYS-2026-ORNEK-002",
        "tanik": "Eş-danışman bilgilendirme e-postası",
    },
]


def configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr, sys.stdin):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


def is_valid_tckn(number: str) -> bool:
    if len(number) != 11 or not number.isdigit() or number[0] == "0":
        return False
    digits = [int(ch) for ch in number]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = sum(digits[0:10]) % 10
    return digits[9] == d10 and digits[10] == d11


def add_business_days(start: date, n: int) -> date:
    cur = start
    added = 0
    while added < n:
        cur += timedelta(days=1)
        if cur.weekday() < 5:
            added += 1
    return cur


def load_events(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Giriş dosyası bulunamadı: {path}")
    suffix = path.suffix.lower()
    if suffix == ".json":
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
        items = raw.get("olaylar", raw) if isinstance(raw, dict) else raw
        if not isinstance(items, list):
            raise ValueError("JSON girişi bir liste veya 'olaylar' anahtarlı nesne olmalıdır.")
        return [{k: "" if v is None else str(v) for k, v in item.items()} for item in items if isinstance(item, dict)]
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(fh)]
    raise ValueError("Desteklenen giriş biçimleri yalnızca .json ve .csv dosyalarıdır.")


def scan_pii_findings(events: list[dict[str, str]]) -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    for idx, ev in enumerate(events, start=1):
        combined = " ".join(str(v) for v in ev.values())
        for m in EMAIL_RE.finditer(combined):
            if m.group(1).lower() not in ALLOWED_EMAIL_DOMAINS:
                findings.append({"satir": str(idx), "tur": "eposta", "mesaj": f"İzin dışı e-posta alanı: {m.group(0)}"})
        if PHONE_RE.search(combined):
            findings.append({"satir": str(idx), "tur": "telefon", "mesaj": "Olası cep telefonu numarası tespit edildi."})
        if LANDLINE_RE.search(combined):
            findings.append({"satir": str(idx), "tur": "sabit_tel", "mesaj": "Olası sabit telefon numarası tespit edildi."})
        for m in TCKN_RE.finditer(combined):
            if is_valid_tckn(m.group(1)):
                findings.append({"satir": str(idx), "tur": "tckn", "mesaj": "Geçerli sağlama toplamına sahip 11 haneli olası TCKN tespit edildi."})
    return findings


def audit_events(events: list[dict[str, str]], anonymize_check: bool = False) -> dict[str, Any]:
    if not events:
        raise ValueError("Denetlenecek en az bir olay kaydı gereklidir.")

    parsed_dates: list[date] = []
    invalid_date_count = 0
    evidence_count = 0
    ebys_count = 0
    witness_count = 0
    unlawful_recording_hits: list[int] = []

    for idx, ev in enumerate(events, start=1):
        raw_date = str(ev.get("tarih", "")).strip()
        try:
            parsed_dates.append(date.fromisoformat(raw_date))
        except ValueError:
            invalid_date_count += 1

        if str(ev.get("kanit", "")).strip():
            evidence_count += 1
        if str(ev.get("ebys_no", "")).strip():
            ebys_count += 1
        if str(ev.get("tanik", "")).strip():
            witness_count += 1

        combined = " ".join(str(v) for v in ev.values())
        if UNLAWFUL_RECORDING_RE.search(combined):
            unlawful_recording_hits.append(idx)

    total = len(events)
    chronological = (
        invalid_date_count == 0
        and len(parsed_dates) == total
        and parsed_dates == sorted(parsed_dates)
    )
    span_days = (max(parsed_dates) - min(parsed_dates)).days if len(parsed_dates) >= 2 else 0
    latest_date = max(parsed_dates) if parsed_dates else None

    score = 0
    strengths: list[str] = []
    risks: list[str] = []

    if invalid_date_count == 0:
        score += 15
        strengths.append("Tüm kayıtların tarihleri ISO (YYYY-MM-DD) biçiminde geçerli.")
    else:
        risks.append(f"{invalid_date_count} kayıtta eksik veya geçersiz tarih biçimi var (YYYY-MM-DD kullanın).")

    if chronological:
        score += 10
        strengths.append("Kayıtlar kronolojik sıraya uygun dizilmiş.")
    else:
        risks.append("Kayıtlar kronolojik sırada değil; tarih sırasına göre düzenleyin.")

    if total >= 3:
        score += 15
        strengths.append(f"En az 3 tekrarlayan kayıt ({total} olay, {span_days} günlük yayılım) sistematik örüntü analizini destekler.")
    elif total == 2:
        score += 8
        risks.append("Yalnızca 2 olay kaydı var; tekrar ve süreklilik boyutunu güçlendirmek için eksik kayıtları tamamlayın.")
    else:
        risks.append("Tekil olay kaydı mobbing sürekliliği açısından zayıftır; münferit çatışma/idari itiraz ayrımını kontrol edin.")

    evidence_ratio = evidence_count / total
    if evidence_ratio >= 0.8:
        score += 20
        strengths.append(f"Yazılı kanıt/belge referansı oranı yüksek (%{round(evidence_ratio * 100)}).")
    elif evidence_ratio >= 0.5:
        score += 12
        risks.append(f"Yazılı kanıt oranı orta düzeyde (%{round(evidence_ratio * 100)}); her olaya yazılı teyit e-postası ekleyin.")
    else:
        risks.append(f"Yazılı kanıt oranı düşük (%{round(evidence_ratio * 100)}); soyut beyanlar ret riskini artırır.")

    if ebys_count >= 1:
        score += 25
        strengths.append(f"Resmî EBYS / evrak kayıt numarası mevcut ({ebys_count} kayıt).")
    else:
        risks.append("Hiç EBYS / evrak kayıt numarası yok; otopsi raporuna göre en sık ret nedenlerinden biridir.")

    if witness_count >= 1:
        score += 10
        strengths.append(f"Tanık veya üçüncü taraf bilgi notu referansı mevcut ({witness_count} kayıt).")
    else:
        risks.append("Tanık notu referansı yok; varsa rıza kapsamında tarihli tanık gözlemi ekleyin.")

    if not unlawful_recording_hits:
        score += 5
    else:
        score = max(0, score - 15)
        risks.append(
            f"Olay satırı {unlawful_recording_hits}: olası izinsiz/gizli kayıt ifadesi tespit edildi; "
            "hukuka aykırı delil ve TCK riski için Delil ve KVKK Rehberini inceleyin."
        )

    pii_findings = scan_pii_findings(events) if anonymize_check else []
    if pii_findings:
        risks.append(
            f"Anonimleştirme taramasında {len(pii_findings)} olası PII bulgusu saptandı; "
            "dosyayı kamuya açık platformlarda paylaşmadan önce maskeleyin."
        )

    deadlines: dict[str, str] = {}
    if latest_date is not None:
        deadlines = {
            "referans_tarih": latest_date.isoformat(),
            "bilgi_edinme_4982_15_is_gunu": add_business_days(latest_date, 15).isoformat(),
            "tihek_on_basvuru_ve_zimni_ret_30_gun": (latest_date + timedelta(days=30)).isoformat(),
            "iyuk_dava_suresi_60_gun": (latest_date + timedelta(days=60)).isoformat(),
            "kdk_6_ay_yaklasik_180_gun": (latest_date + timedelta(days=180)).isoformat(),
        }

    status = "HAZIR" if score >= 80 else ("GELISTIRILMELI" if score >= 50 else "YUKSEK_RET_RISKI")
    return {
        "ozet": {
            "olay_sayisi": total,
            "gecersiz_tarih": invalid_date_count,
            "kronolojik_sira": chronological,
            "gun_araligi": span_days,
            "yazili_kanit_orani": round(evidence_ratio, 3),
            "ebys_kayit_sayisi": ebys_count,
            "tanik_referans_sayisi": witness_count,
            "izinsiz_kayit_uyari_satirlari": unlawful_recording_hits,
        },
        "hazirlik_skoru": score,
        "durum": status,
        "guclu_yonler": strengths,
        "eksik_ve_riskler": risks,
        "sure_hatirlatmalari": deadlines,
        "pii_bulgulari": pii_findings,
    }


def render_markdown(res: dict[str, Any]) -> str:
    o = res["ozet"]
    lines = [
        "# Başvuru Dosyası Hazırlık ve Otopsi Ön Denetim Raporu",
        "",
        f"> **Hazırlık Skoru:** `{res['hazirlik_skoru']}/100` · **Durum:** `{res['durum']}` · **Olay Sayısı:** `{o['olay_sayisi']}`",
        "> *Not: Bu rapor genel süreç kontrolüdür; hukuki mütalaa yerine geçmez. Süreleri resmî tatil ve adli tatil yönünden ayrıca doğrulayın.*",
        "",
        "## Özet Metrikler",
        "",
        f"- **Tarih Yayılımı:** {o['gun_araligi']} gün (kronolojik: `{'evet' if o['kronolojik_sira'] else 'hayir'}`)",
        f"- **Yazılı Kanıt Oranı:** %{round(o['yazili_kanit_orani'] * 100)}",
        f"- **EBYS / Evrak Kayıt Sayısı:** {o['ebys_kayit_sayisi']}",
        f"- **Tanık Referansı Sayısı:** {o['tanik_referans_sayisi']}",
        "",
        "## Güçlü Yönler",
        "",
    ]
    for s in res["guclu_yonler"] or ["Belirgin güçlü yön kaydı oluşmadı."]:
        lines.append(f"- {s}")
    lines.extend(["", "## Eksikler ve Ret Riskleri", ""])
    for r in res["eksik_ve_riskler"] or ["Önemli eksik/risk tespit edilmedi."]:
        lines.append(f"- {r}")

    if res["sure_hatirlatmalari"]:
        d = res["sure_hatirlatmalari"]
        lines.extend(
            [
                "",
                f"## Referans Süre Hatırlatmaları (Son Tarih: `{d['referans_tarih']}`)",
                "",
                f"- **4982 Bilgi Edinme (15 iş günü):** `{d['bilgi_edinme_4982_15_is_gunu']}`",
                f"- **Zımni Ret / TİHEK Ön Başvuru (30 gün):** `{d['tihek_on_basvuru_ve_zimni_ret_30_gun']}`",
                f"- **İYUK İdari Yargı (60 gün — adli tatil hariç):** `{d['iyuk_dava_suresi_60_gun']}`",
                f"- **KDK (6 ay / ~180 gün):** `{d['kdk_6_ay_yaklasik_180_gun']}`",
            ]
        )

    if res["pii_bulgulari"]:
        lines.extend(["", "## PII / Anonimleştirme Uyarıları", ""])
        for p in res["pii_bulgulari"]:
            lines.append(f"- **Satır {p['satir']} (`{p['tur']}`):** {p['mesaj']}")
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="akademik-ayna %100 yerel başvuru dosyası hazırlık ve otopsi ön denetleyicisi."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--sample", action="store_true", help="Kurgusal/anonim örnek olay günlüğünü denetler.")
    src.add_argument("--input", type=Path, metavar="DOSYA", help="Yerel olay günlüğü (.json veya .csv).")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Çıktı biçimi.")
    parser.add_argument("--anonymize-check", action="store_true", help="Olası TCKN/telefon/e-posta PII taraması yapar.")
    parser.add_argument("--output", type=Path, metavar="DOSYA", help="Raporu belirtilen UTF-8 dosyaya yazar.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)

    try:
        events = SAMPLE_EVENTS if args.sample else load_events(args.input)
        result = audit_events(events, anonymize_check=args.anonymize_check)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Hata: {exc}", file=sys.stderr)
        return 1

    output_text = (
        json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.format == "json"
        else render_markdown(result)
    )
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output_text, encoding="utf-8")
        print(f"Denetim raporu kaydedildi: {args.output}", file=sys.stderr)
    else:
        print(output_text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
