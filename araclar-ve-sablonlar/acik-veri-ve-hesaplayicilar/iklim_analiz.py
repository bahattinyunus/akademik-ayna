#!/usr/bin/env python3
"""
akademik-ayna — Anonim Kampüs İklim Anketi Analiz Aracı (MIT Lisansı).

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

Sıfır dış bağımlılıklı (yalnızca Python 3.10+ standart kütüphanesi) CLI aracı.
Birim bazında ve genel toplamda 5 boyut (A-E) ile 25 madde (q01-q25) için:
  - Ortalama, Standart Sapma (SD), Medyan, IQR (Q3 - Q1)
  - Bottom-2-Box (1 veya 2 verilen madde yanıtlarının yüzdesi)
  - Cronbach Alfa (α)
  - Risk Düzeyi sınıflandırması
  - k-anonimlik birincil bastırması (SUPPRESSED_K10) ve tek birim bastırıldığında
    genel toplamdan sızıntıyı önleyen ikincil bastırma (SUPPRESSED_SECONDARY)
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

SUPPRESSED_PRIMARY = "SUPPRESSED_K10"
SUPPRESSED_SECONDARY = "SUPPRESSED_SECONDARY"
PUBLISHED = "YAYIMLANDI"
TOTAL_LABEL = "TUM_BIRIMLER"

ITEM_COLUMNS = [f"q{i:02d}" for i in range(1, 26)]

DIMENSIONS: list[tuple[str, str, list[str]]] = [
    ("A", "Değerlendirme ve Karar Şeffaflığı", [f"q{i:02d}" for i in range(1, 6)]),
    ("B", "İletişim Kültürü ve Saygı", [f"q{i:02d}" for i in range(6, 11)]),
    ("C", "Görev, Yük ve Emek Adaleti", [f"q{i:02d}" for i in range(11, 16)]),
    ("D", "Denetim, Güvenlik ve Başvuru Kanalları", [f"q{i:02d}" for i in range(16, 21)]),
    ("E", "Akran İklimi ve Dijital Ortam", [f"q{i:02d}" for i in range(21, 26)]),
    ("GENEL", "Genel İklim İndeksi", list(ITEM_COLUMNS)),
]


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def percentile_linear(sorted_values: list[float], p: float) -> float:
    """Doğrusal interpolasyonlu (R-7 / NumPy varsayılanı) yüzdelik dilim."""
    n = len(sorted_values)
    if n == 0:
        raise ValueError("Boş dizi için yüzdelik hesaplanamaz.")
    if n == 1:
        return sorted_values[0]
    pos = p * (n - 1)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return sorted_values[lo]
    weight = pos - lo
    return sorted_values[lo] * (1.0 - weight) + sorted_values[hi] * weight


def cronbach_alpha(rows: list[dict[str, int]], items: list[str]) -> float | None:
    """Standart Cronbach Alfa hesaplar; varyans 0 veya yeterli gözlem yoksa None döner."""
    k = len(items)
    n = len(rows)
    if k < 2 or n < 2:
        return None
    row_totals = [sum(row[col] for col in items) for row in rows]
    total_var = statistics.variance(row_totals)
    if total_var == 0:
        return None
    item_var_sum = sum(statistics.variance(row[col] for row in rows) for col in items)
    alpha = (k / (k - 1)) * (1.0 - (item_var_sum / total_var))
    return round(alpha, 3)


def classify_risk(mean_score: float) -> str:
    if mean_score >= 4.0:
        return "Düşük risk"
    if mean_score >= 3.0:
        return "Orta / İzleme"
    if mean_score >= 2.0:
        return "Yüksek risk"
    return "Kritik sistemik sinyal"


def load_survey_csv(csv_path: Path) -> list[dict[str, Any]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV dosyası bulunamadı: {csv_path}")

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV dosyası boş veya başlık satırı eksik.")

        fieldnames = [name.strip() for name in reader.fieldnames]
        required = {"birim_kodu", *ITEM_COLUMNS}
        missing = sorted(required - set(fieldnames))
        if missing:
            raise ValueError(f"Eksik zorunlu sütun(lar): {', '.join(missing)}")

        records: list[dict[str, Any]] = []
        for line_no, raw_row in enumerate(reader, start=2):
            birim_kodu = (raw_row.get("birim_kodu") or "").strip()
            if not birim_kodu:
                raise ValueError(f"Satır {line_no}: 'birim_kodu' alanı boş olamaz.")

            scores: dict[str, int] = {}
            for col in ITEM_COLUMNS:
                raw_val = (raw_row.get(col) or "").strip()
                if raw_val == "":
                    raise ValueError(f"Satır {line_no}: '{col}' değeri boş.")
                try:
                    val = int(raw_val)
                except ValueError as exc:
                    raise ValueError(
                        f"Satır {line_no}: '{col}' tamsayı olmalı (bulunan: {raw_val!r})."
                    ) from exc
                if not 1 <= val <= 5:
                    raise ValueError(
                        f"Satır {line_no}: '{col}' 1-5 aralığında olmalı (bulunan: {val})."
                    )
                scores[col] = val

            records.append({"birim_kodu": birim_kodu, "scores": scores})

    if not records:
        raise ValueError("CSV dosyasında hiç yanıt satırı bulunamadı.")
    return records


def compute_dimension_stats(
    score_rows: list[dict[str, int]],
    code: str,
    label: str,
    items: list[str],
) -> dict[str, Any]:
    respondent_means = [
        sum(row[col] for col in items) / len(items) for row in score_rows
    ]
    sorted_means = sorted(respondent_means)
    mean_val = statistics.fmean(respondent_means)
    sd_val = statistics.stdev(respondent_means) if len(respondent_means) >= 2 else None
    median_val = statistics.median(sorted_means)
    q1 = percentile_linear(sorted_means, 0.25)
    q3 = percentile_linear(sorted_means, 0.75)
    iqr_val = q3 - q1

    total_responses = len(score_rows) * len(items)
    bottom2_count = sum(
        1 for row in score_rows for col in items if row[col] in (1, 2)
    )
    bottom2_pct = (bottom2_count / total_responses) * 100.0
    alpha = cronbach_alpha(score_rows, items)

    return {
        "boyut_kodu": code,
        "boyut_adi": label,
        "madde_sayisi": len(items),
        "ortalama": round(mean_val, 2),
        "sd": round(sd_val, 2) if sd_val is not None else None,
        "medyan": round(median_val, 2),
        "iqr": round(iqr_val, 2),
        "bottom_2_box_yuzde": round(bottom2_pct, 1),
        "cronbach_alfa": alpha,
        "risk_duzeyi": classify_risk(mean_val),
    }


def apply_suppression(
    grouped: dict[str, list[dict[str, int]]],
    min_k: int,
) -> dict[str, str]:
    statuses: dict[str, str] = {}
    primary_suppressed: list[str] = []
    published_candidates: list[tuple[int, str]] = []

    for unit in sorted(grouped.keys()):
        n = len(grouped[unit])
        if n < min_k:
            statuses[unit] = SUPPRESSED_PRIMARY
            primary_suppressed.append(unit)
        else:
            statuses[unit] = PUBLISHED
            published_candidates.append((n, unit))

    # Tek bir birim birincil bastırıldığında genel toplamdan fark alınarak
    # gizli birimin skorları veya kişi sayısı geri hesaplanabilir.
    # Bunu önlemek için en küçük ikinci birim ikincil bastırmaya alınır.
    if len(primary_suppressed) == 1 and published_candidates:
        published_candidates.sort(key=lambda pair: (pair[0], pair[1]))
        _, secondary_unit = published_candidates[0]
        statuses[secondary_unit] = SUPPRESSED_SECONDARY

    return statuses


def analyze_records(records: list[dict[str, Any]], csv_path: Path, min_k: int) -> dict[str, Any]:
    grouped: dict[str, list[dict[str, int]]] = defaultdict(list)
    all_score_rows: list[dict[str, int]] = []
    for rec in records:
        grouped[rec["birim_kodu"]].append(rec["scores"])
        all_score_rows.append(rec["scores"])

    statuses = apply_suppression(grouped, min_k)

    primary_count = sum(1 for st in statuses.values() if st == SUPPRESSED_PRIMARY)
    secondary_count = sum(1 for st in statuses.values() if st == SUPPRESSED_SECONDARY)
    published_count = sum(1 for st in statuses.values() if st == PUBLISHED)

    birimler_out: list[dict[str, Any]] = []
    for unit in sorted(grouped.keys()):
        status = statuses[unit]
        unit_rows = grouped[unit]
        if status == PUBLISHED:
            dims = [
                compute_dimension_stats(unit_rows, code, label, items)
                for code, label, items in DIMENSIONS
            ]
            birimler_out.append(
                {
                    "birim_kodu": unit,
                    "durum": status,
                    "n": len(unit_rows),
                    "boyutlar": dims,
                }
            )
        else:
            reason = (
                f"Yanıt sayısı asgari eşik (min_k={min_k}) altında olduğu için birincil bastırıldı."
                if status == SUPPRESSED_PRIMARY
                else "Tek bir birincil bastırma bulunduğundan genel toplamdan sızıntıyı önlemek için ikincil (tamamlayıcı) bastırma uygulandı."
            )
            birimler_out.append(
                {
                    "birim_kodu": unit,
                    "durum": status,
                    "n": status,
                    "aciklama": reason,
                    "boyutlar": None,
                }
            )

    total_n = len(all_score_rows)
    if total_n >= min_k:
        genel_toplam: dict[str, Any] = {
            "birim_kodu": TOTAL_LABEL,
            "durum": PUBLISHED,
            "n": total_n,
            "boyutlar": [
                compute_dimension_stats(all_score_rows, code, label, items)
                for code, label, items in DIMENSIONS
            ],
        }
    else:
        genel_toplam = {
            "birim_kodu": TOTAL_LABEL,
            "durum": SUPPRESSED_PRIMARY,
            "n": SUPPRESSED_PRIMARY,
            "aciklama": f"Genel toplam yanıt sayısı asgari eşik (min_k={min_k}) altında.",
            "boyutlar": None,
        }

    return {
        "meta": {
            "kaynak_dosya": csv_path.name,
            "min_k": min_k,
            "birincil_bastirma_kodu": SUPPRESSED_PRIMARY,
            "ikincil_bastirma_kodu": SUPPRESSED_SECONDARY,
            "toplam_birim_sayisi": len(grouped),
            "toplam_yanit_sayisi": total_n,
        },
        "bastirma_ozeti": {
            "yayimlanan_birim_sayisi": published_count,
            "birincil_bastirilan_birim_sayisi": primary_count,
            "ikincil_bastirilan_birim_sayisi": secondary_count,
            "guvenlik_notu": (
                "Bastırılan birimlerin tam kişi sayısı (n) ve boyut skorları "
                "yeniden kimliklendirmeyi ve toplamdan fark çıkarımını önlemek için gizlenmiştir."
            ),
        },
        "genel_toplam": genel_toplam,
        "birimler": birimler_out,
    }


def fmt_num(val: float | None, decimals: int = 2) -> str:
    if val is None:
        return "—"
    return f"{val:.{decimals}f}"


def fmt_pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"%{val:.1f}"


def render_dim_table(boyutlar: list[dict[str, Any]]) -> list[str]:
    lines = [
        "| Boyut | Ad | Ortalama | SD | Medyan | IQR | Bottom-2-Box | Cronbach α | Risk Düzeyi |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for dim in boyutlar:
        lines.append(
            f"| `{dim['boyut_kodu']}` | {dim['boyut_adi']} "
            f"| {fmt_num(dim['ortalama'])} | {fmt_num(dim['sd'])} "
            f"| {fmt_num(dim['medyan'])} | {fmt_num(dim['iqr'])} "
            f"| {fmt_pct(dim['bottom_2_box_yuzde'])} | {fmt_num(dim['cronbach_alfa'], 3)} "
            f"| {dim['risk_duzeyi']} |"
        )
    return lines


def render_markdown(report: dict[str, Any]) -> str:
    meta = report["meta"]
    sup = report["bastirma_ozeti"]
    lines: list[str] = [
        "# Anonim Kampüs İklim Anketi Analiz Raporu",
        "",
        f"- **Kaynak dosya:** `{meta['kaynak_dosya']}`",
        f"- **Asgari raporlama eşiği (`min_k`):** `{meta['min_k']}`",
        f"- **Toplam birim / yanıt:** `{meta['toplam_birim_sayisi']}` birim / `n = {meta['toplam_yanit_sayisi']}`",
        (
            f"- **Bastırma özeti:** `{sup['yayimlanan_birim_sayisi']}` yayımlandı · "
            f"`{sup['birincil_bastirilan_birim_sayisi']}` birincil (`{SUPPRESSED_PRIMARY}`) · "
            f"`{sup['ikincil_bastirilan_birim_sayisi']}` ikincil (`{SUPPRESSED_SECONDARY}`)"
        ),
        "",
        "## Birim Gizlilik ve Bastırma Durumu",
        "",
        "| Birim Kodu | Durum | Raporlanan `n` | Açıklama |",
        "| :--- | :---: | :---: | :--- |",
    ]

    for unit in report["birimler"]:
        if unit["durum"] == PUBLISHED:
            lines.append(
                f"| `{unit['birim_kodu']}` | `{unit['durum']}` | `{unit['n']}` | Asgari eşiği karşılıyor; toplulaştırılmış skorlar aşağıdadır. |"
            )
        else:
            lines.append(
                f"| `{unit['birim_kodu']}` | `{unit['durum']}` | `{unit['n']}` | {unit['aciklama']} |"
            )

    lines.extend(["", f"## Genel Toplam (`{TOTAL_LABEL}`)", ""])
    genel = report["genel_toplam"]
    if genel["durum"] == PUBLISHED:
        lines.append(f"Tüm birimlerden gelen anonim yanıtlar (`n = {genel['n']}`):")
        lines.append("")
        lines.extend(render_dim_table(genel["boyutlar"]))
    else:
        lines.append(f"> **{genel['durum']}:** {genel['aciklama']}")

    lines.extend(["", "## Yayımlanan Birim Bazlı Sonuçlar", ""])
    any_published = False
    for unit in report["birimler"]:
        if unit["durum"] != PUBLISHED:
            continue
        any_published = True
        lines.append(f"### `{unit['birim_kodu']}` (`n = {unit['n']}`)")
        lines.append("")
        lines.extend(render_dim_table(unit["boyutlar"]))
        lines.append("")

    if not any_published:
        lines.append("> Asgari eşik ve ikincil bastırma kuralları nedeniyle ayrı yayımlanabilen birim bulunmamaktadır.")
        lines.append("")

    lines.extend(
        [
            "## Yöntem Notları",
            "",
            "- **Ölçek:** 1–5 Likert (`q01`–`q25`), tüm maddeler pozitif yönlüdür (düşük skor = yüksek yapısal risk).",
            "- **Bottom-2-Box:** İlgili boyuttaki tüm madde yanıtları içinde `1` veya `2` seçilme yüzdesi.",
            "- **IQR:** Çeyrekler arası genişlik (`Q3 - Q1`, doğrusal interpolasyonlu).",
            "- **Cronbach α:** Boyut içi iç tutarlılık katsayısı; varyans `0` veya `n < 2` ise `—` olarak gösterilir.",
            "- **Risk eşikleri:** `4.00–5.00` Düşük risk · `3.00–3.99` Orta / İzleme · `2.00–2.99` Yüksek risk · `1.00–1.99` Kritik sistemik sinyal.",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Anonim kampüs iklim anketi CSV dosyasını k-anonimlik bastırmasıyla analiz eder."
    )
    parser.add_argument(
        "csv_path",
        type=Path,
        help="Analiz edilecek ham/anonim anket CSV dosyasının yolu.",
    )
    parser.add_argument(
        "--min-k",
        type=int,
        default=10,
        help="Asgari birim raporlama eşiği (varsayılan: 10).",
    )
    parser.add_argument(
        "--format",
        dest="output_format",
        choices=("markdown", "json"),
        default="markdown",
        help="Çıktı biçimi (varsayılan: markdown).",
    )
    args = parser.parse_args(argv)
    if args.min_k < 1:
        parser.error("--min-k en az 1 olmalıdır.")
    return args


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)
    try:
        records = load_survey_csv(args.csv_path)
        report = analyze_records(records, args.csv_path, args.min_k)
    except Exception as exc:
        print(f"HATA: {exc}", file=sys.stderr)
        return 1

    if args.output_format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
