#!/usr/bin/env python3
"""
akademik-ayna — Yıllık Anonim Şeffaflık Raporu Doğrulayıcı (MIT Lisansı).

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
`seffaflik_raporu_sema.json` şema kurallarının yanı sıra k-anonimlik birincil/ikincil
bastırma sızıntısı ve alt kırılım toplam tutarlılığı denetimlerini yürütür.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

SUPPRESSED_PRIMARY = "SUPPRESSED_K10"
SUPPRESSED_SECONDARY = "SUPPRESSED_SECONDARY"
SUPPRESSION_CODES = {SUPPRESSED_PRIMARY, SUPPRESSED_SECONDARY}

SCHEMA_VERSION = "1.0.0"
VALID_VERI_TURLERI = {"kurgusal-ornek", "anonimlestirilmis-kurumsal"}
VALID_EKSENLER = {"OA", "AA", "AD", "ID"}
VALID_BOYUTLAR = {"A", "B", "C", "D", "E"}
VALID_RISK_DUZEYLERI = {
    "Düşük risk",
    "Orta / İzleme",
    "Yüksek risk",
    "Kritik sistemik sinyal",
    SUPPRESSED_PRIMARY,
    SUPPRESSED_SECONDARY,
}
VALID_AKSIYON_DURUMLARI = {"planlandi", "devam_ediyor", "tamamlandi", "izlemede"}

RE_RAPOR_ID = re.compile(r"^[A-Z0-9_-]{4,64}$", re.ASCII)
RE_KURUM_KODU = re.compile(r"^[A-Z0-9_-]{3,40}$", re.ASCII)
RE_AKADEMIK_YIL = re.compile(r"^\d{4}-\d{4}$", re.ASCII)
RE_HEDEF_DONEM = re.compile(r"^\d{4}-Q[1-4]$", re.ASCII)
RE_BIRIM_GRUBU = re.compile(r"^[A-Z0-9_-]{3,40}$", re.ASCII)
RE_KOK_NEDEN_KOD = re.compile(r"^[A-Z]{1,3}\d{1,3}$", re.ASCII)
RE_AKSIYON_KODU = re.compile(r"^[A-Z0-9_-]{3,24}$", re.ASCII)
RE_ISO_DATE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$", re.ASCII)

ROOT_REQUIRED = (
    "sema_surumu",
    "rapor_id",
    "veri_turu",
    "kurum_kodu",
    "rapor_donemi",
    "gizlilik_politikasi",
    "basvuru_ozeti",
    "eksen_dagilimi",
    "birim_x_kanal_matrisi",
    "sla_metrikleri",
    "misilleme_ve_guvenlik",
    "iklim_anketi_ozeti",
    "yapisal_kok_nedenler",
    "duzeltici_aksiyonlar",
)

COUNT_KEYS = (
    "toplam_basvuru",
    "onleyici_kanal_cozulen",
    "resmi_kurula_yonlendirilen",
    "acik_dosya",
    "kapsam_disi_kapanan",
)


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_number(value: Any) -> bool:
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return math.isfinite(float(value))
    return False


def _is_suppression_code(value: Any) -> bool:
    return isinstance(value, str) and value in SUPPRESSION_CODES


class _Validator:
    def __init__(self) -> None:
        self.errors: list[dict[str, str]] = []
        self.warnings: list[dict[str, str]] = []

    def error(self, path: str, rule: str, message: str) -> None:
        self.errors.append({"yol": path, "kural": rule, "mesaj": message})

    def warn(self, path: str, rule: str, message: str) -> None:
        self.warnings.append({"yol": path, "kural": rule, "mesaj": message})

    def check_object(
        self,
        obj: Any,
        path: str,
        required: tuple[str, ...],
        allowed: set[str] | None = None,
    ) -> bool:
        if not isinstance(obj, dict):
            self.error(path, "type", "Nesne (object) bekleniyordu.")
            return False
        allowed_keys = allowed if allowed is not None else set(required)
        for key in required:
            if key not in obj:
                self.error(f"{path}.{key}", "required", f"Zorunlu alan eksik: '{key}'.")
        for key in obj:
            if key not in allowed_keys:
                self.error(
                    f"{path}.{key}",
                    "additionalProperties",
                    f"Şemada tanımlı olmayan ek alan: '{key}'.",
                )
        return True

    def check_string(
        self,
        value: Any,
        path: str,
        *,
        min_length: int | None = None,
        pattern: re.Pattern[str] | None = None,
        const: str | None = None,
        enum: set[str] | None = None,
    ) -> bool:
        if not isinstance(value, str):
            self.error(path, "type", "Metin (string) bekleniyordu.")
            return False
        ok = True
        if const is not None and value != const:
            self.error(path, "const", f"Sabit değer '{const}' olmalı (bulunan: {value!r}).")
            ok = False
        if enum is not None and value not in enum:
            allowed_str = ", ".join(sorted(enum))
            self.error(path, "enum", f"Geçersiz değer {value!r}. İzin verilenler: {allowed_str}.")
            ok = False
        if min_length is not None and len(value) < min_length:
            self.error(
                path,
                "minLength",
                f"En az {min_length} karakter olmalı (bulunan: {len(value)}).",
            )
            ok = False
        if pattern is not None and not pattern.fullmatch(value):
            self.error(
                path,
                "pattern",
                f"Değer desenle ({pattern.pattern}) uyuşmuyor: {value!r}.",
            )
            ok = False
        return ok

    def check_iso_date(self, value: Any, path: str) -> dt.date | None:
        if not isinstance(value, str):
            self.error(path, "type", "ISO tarih metni (YYYY-MM-DD) bekleniyordu.")
            return None
        match = RE_ISO_DATE.fullmatch(value)
        if not match:
            self.error(path, "format", f"Tarih 'YYYY-MM-DD' biçiminde olmalı (bulunan: {value!r}).")
            return None
        year, month, day = int(match.group(1)), int(match.group(2)), int(match.group(3))
        try:
            return dt.date(year, month, day)
        except ValueError:
            self.error(path, "format", f"Geçersiz takvim tarihi: {value!r}.")
            return None

    def check_suppressible_int(self, value: Any, path: str) -> None:
        if _is_suppression_code(value):
            return
        if not _is_int(value):
            self.error(
                path,
                "bastirilabilir_sayi",
                f"0 veya üzeri tam sayı ya da bastırma kodu ({SUPPRESSED_PRIMARY}/{SUPPRESSED_SECONDARY}) bekleniyordu.",
            )
            return
        if value < 0:
            self.error(path, "minimum", f"Değer >= 0 olmalı (bulunan: {value}).")

    def check_suppressible_number(
        self,
        value: Any,
        path: str,
        *,
        minimum: float = 0.0,
        maximum: float | None = None,
        allow_null: bool = False,
        rule_name: str = "bastirilabilir_ondalik",
    ) -> None:
        if allow_null and value is None:
            return
        if _is_suppression_code(value):
            return
        if not _is_number(value):
            extra = ", null" if allow_null else ""
            self.error(
                path,
                rule_name,
                f"Sayısal değer{extra} veya bastırma kodu ({SUPPRESSED_PRIMARY}/{SUPPRESSED_SECONDARY}) bekleniyordu.",
            )
            return
        num = float(value)
        if num < minimum:
            self.error(path, "minimum", f"Değer >= {minimum} olmalı (bulunan: {value}).")
        if maximum is not None and num > maximum:
            self.error(path, "maximum", f"Değer <= {maximum} olmalı (bulunan: {value}).")

    def check_duration(self, value: Any, path: str) -> None:
        req = (
            "hedef_is_gunu",
            "orneklem_sayisi",
            "medyan",
            "iqr",
            "p90",
            "ortalama",
        )
        if not self.check_object(value, path, req):
            return
        if "hedef_is_gunu" in value:
            hedef = value["hedef_is_gunu"]
            if not _is_int(hedef):
                self.error(f"{path}.hedef_is_gunu", "type", "Tam sayı bekleniyordu.")
            elif hedef < 1:
                self.error(f"{path}.hedef_is_gunu", "minimum", f"hedef_is_gunu >= 1 olmalı (bulunan: {hedef}).")
        if "orneklem_sayisi" in value:
            self.check_suppressible_int(value["orneklem_sayisi"], f"{path}.orneklem_sayisi")
        for field in ("medyan", "iqr", "p90", "ortalama"):
            if field in value:
                self.check_suppressible_number(
                    value[field],
                    f"{path}.{field}",
                    minimum=0.0,
                    allow_null=True,
                    rule_name="sure_dagilimi",
                )

    def check_count_consistency(self, obj: dict[str, Any], path: str) -> None:
        if all(key in obj and _is_int(obj[key]) and obj[key] >= 0 for key in COUNT_KEYS):
            total = obj["toplam_basvuru"]
            breakdown_sum = (
                obj["onleyici_kanal_cozulen"]
                + obj["resmi_kurula_yonlendirilen"]
                + obj["acik_dosya"]
                + obj["kapsam_disi_kapanan"]
            )
            if breakdown_sum != total:
                self.error(
                    path,
                    "tutarlilik_toplam",
                    (
                        f"Alt kırılım toplamı ({breakdown_sum}) 'toplam_basvuru' "
                        f"değerine ({total}) eşit değil."
                    ),
                )


def validate_report(data: Any) -> dict[str, Any]:
    """Rapor JSON nesnesini şema, tutarlılık ve k-anonimlik kurallarına göre doğrular."""
    v = _Validator()
    k_threshold = 10

    if not v.check_object(data, "$", ROOT_REQUIRED):
        return {
            "gecerli": False,
            "hata_sayisi": len(v.errors),
            "uyari_sayisi": len(v.warnings),
            "hatalar": v.errors,
            "uyarilar": v.warnings,
            "ozet": {},
        }

    if "sema_surumu" in data:
        v.check_string(data["sema_surumu"], "$.sema_surumu", const=SCHEMA_VERSION)
    if "rapor_id" in data:
        v.check_string(data["rapor_id"], "$.rapor_id", pattern=RE_RAPOR_ID)
    if "veri_turu" in data:
        v.check_string(data["veri_turu"], "$.veri_turu", enum=VALID_VERI_TURLERI)
    if "kurum_kodu" in data:
        v.check_string(data["kurum_kodu"], "$.kurum_kodu", pattern=RE_KURUM_KODU)

    # rapor_donemi
    donem = data.get("rapor_donemi")
    if "rapor_donemi" in data and v.check_object(
        donem,
        "$.rapor_donemi",
        ("akademik_yil", "baslangic_tarihi", "bitis_tarihi", "yayim_tarihi"),
    ):
        if "akademik_yil" in donem:
            v.check_string(donem["akademik_yil"], "$.rapor_donemi.akademik_yil", pattern=RE_AKADEMIK_YIL)
        baslangic = v.check_iso_date(donem["baslangic_tarihi"], "$.rapor_donemi.baslangic_tarihi") if "baslangic_tarihi" in donem else None
        bitis = v.check_iso_date(donem["bitis_tarihi"], "$.rapor_donemi.bitis_tarihi") if "bitis_tarihi" in donem else None
        if "yayim_tarihi" in donem:
            v.check_iso_date(donem["yayim_tarihi"], "$.rapor_donemi.yayim_tarihi")
        if baslangic is not None and bitis is not None and baslangic > bitis:
            v.error(
                "$.rapor_donemi",
                "tarih_sirasi",
                f"baslangic_tarihi ({baslangic.isoformat()}) bitis_tarihi ({bitis.isoformat()}) tarihinden sonra olamaz.",
            )

    # gizlilik_politikasi
    gp = data.get("gizlilik_politikasi")
    if "gizlilik_politikasi" in data and v.check_object(
        gp,
        "$.gizlilik_politikasi",
        (
            "asgari_esik_k",
            "birincil_bastirma_kodu",
            "ikincil_bastirma_kodu",
            "ikincil_bastirma_uygulandi",
            "aciklama",
        ),
    ):
        if "asgari_esik_k" in gp:
            esik = gp["asgari_esik_k"]
            if not _is_int(esik):
                v.error("$.gizlilik_politikasi.asgari_esik_k", "type", "Tam sayı bekleniyordu.")
            elif esik < 10:
                v.error(
                    "$.gizlilik_politikasi.asgari_esik_k",
                    "minimum",
                    f"k-anonimlik asgari eşiği en az 10 olmalıdır (bulunan: {esik}).",
                )
            else:
                k_threshold = esik
        if "birincil_bastirma_kodu" in gp:
            v.check_string(
                gp["birincil_bastirma_kodu"],
                "$.gizlilik_politikasi.birincil_bastirma_kodu",
                const=SUPPRESSED_PRIMARY,
            )
        if "ikincil_bastirma_kodu" in gp:
            v.check_string(
                gp["ikincil_bastirma_kodu"],
                "$.gizlilik_politikasi.ikincil_bastirma_kodu",
                const=SUPPRESSED_SECONDARY,
            )
        if "ikincil_bastirma_uygulandi" in gp and not isinstance(gp["ikincil_bastirma_uygulandi"], bool):
            v.error(
                "$.gizlilik_politikasi.ikincil_bastirma_uygulandi",
                "type",
                "Mantıksal değer (boolean) bekleniyordu.",
            )
        if "aciklama" in gp:
            v.check_string(gp["aciklama"], "$.gizlilik_politikasi.aciklama", min_length=10)

    # basvuru_ozeti
    bo = data.get("basvuru_ozeti")
    if "basvuru_ozeti" in data and v.check_object(bo, "$.basvuru_ozeti", COUNT_KEYS):
        for key in COUNT_KEYS:
            if key in bo:
                v.check_suppressible_int(bo[key], f"$.basvuru_ozeti.{key}")
        v.check_count_consistency(bo, "$.basvuru_ozeti")

    # eksen_dagilimi
    eksenler = data.get("eksen_dagilimi")
    if "eksen_dagilimi" in data:
        if not isinstance(eksenler, list):
            v.error("$.eksen_dagilimi", "type", "Dizi (array) bekleniyordu.")
        else:
            if len(eksenler) != 4:
                v.error(
                    "$.eksen_dagilimi",
                    "items_count",
                    f"eksen_dagilimi tam 4 öğe içermelidir (bulunan: {len(eksenler)}).",
                )
            seen_axes: set[str] = set()
            req_axis = ("eksen_kodu", "eksen_adi", *COUNT_KEYS)
            for idx, item in enumerate(eksenler):
                ipath = f"$.eksen_dagilimi[{idx}]"
                if not v.check_object(item, ipath, req_axis):
                    continue
                if "eksen_kodu" in item:
                    if v.check_string(item["eksen_kodu"], f"{ipath}.eksen_kodu", enum=VALID_EKSENLER):
                        code = item["eksen_kodu"]
                        if code in seen_axes:
                            v.error(
                                f"{ipath}.eksen_kodu",
                                "unique_eksen",
                                f"Tekrarlanan eksen kodu: '{code}'.",
                            )
                        seen_axes.add(code)
                if "eksen_adi" in item:
                    v.check_string(item["eksen_adi"], f"{ipath}.eksen_adi", min_length=3)
                for key in COUNT_KEYS:
                    if key in item:
                        v.check_suppressible_int(item[key], f"{ipath}.{key}")
                v.check_count_consistency(item, ipath)
            missing_axes = sorted(VALID_EKSENLER - seen_axes)
            if missing_axes:
                v.error(
                    "$.eksen_dagilimi",
                    "eksik_eksen",
                    f"Eksik eksen kodu/kodları: {', '.join(missing_axes)}.",
                )

    # birim_x_kanal_matrisi
    matris = data.get("birim_x_kanal_matrisi")
    if "birim_x_kanal_matrisi" in data and v.check_object(
        matris,
        "$.birim_x_kanal_matrisi",
        ("aciklama", "sutun_toplamlari", "genel_toplam", "satirlar"),
    ):
        if "aciklama" in matris:
            v.check_string(matris["aciklama"], "$.birim_x_kanal_matrisi.aciklama", min_length=10)
        sutun_toplamlari = matris.get("sutun_toplamlari")
        col_totals_valid = False
        if "sutun_toplamlari" in matris and v.check_object(
            sutun_toplamlari,
            "$.birim_x_kanal_matrisi.sutun_toplamlari",
            ("onleyici_kanal", "resmi_yonlendirme"),
        ):
            col_totals_valid = True
            for col in ("onleyici_kanal", "resmi_yonlendirme"):
                if col in sutun_toplamlari:
                    v.check_suppressible_int(
                        sutun_toplamlari[col],
                        f"$.birim_x_kanal_matrisi.sutun_toplamlari.{col}",
                    )
        if "genel_toplam" in matris:
            v.check_suppressible_int(matris["genel_toplam"], "$.birim_x_kanal_matrisi.genel_toplam")

        satirlar = matris.get("satirlar")
        if "satirlar" in matris:
            if not isinstance(satirlar, list):
                v.error("$.birim_x_kanal_matrisi.satirlar", "type", "Dizi (array) bekleniyordu.")
            else:
                if len(satirlar) < 2:
                    v.error(
                        "$.birim_x_kanal_matrisi.satirlar",
                        "minItems",
                        f"satirlar en az 2 öğe içermelidir (bulunan: {len(satirlar)}).",
                    )
                col_suppressed: dict[str, int] = {"onleyici_kanal": 0, "resmi_yonlendirme": 0}
                col_all_int: dict[str, bool] = {"onleyici_kanal": True, "resmi_yonlendirme": True}
                col_sums: dict[str, int] = {"onleyici_kanal": 0, "resmi_yonlendirme": 0}
                row_totals_all_int = True
                row_totals_sum = 0

                for idx, row in enumerate(satirlar):
                    rpath = f"$.birim_x_kanal_matrisi.satirlar[{idx}]"
                    if not v.check_object(
                        row,
                        rpath,
                        ("birim_grubu_kodu", "onleyici_kanal", "resmi_yonlendirme", "satir_toplam"),
                    ):
                        row_totals_all_int = False
                        col_all_int["onleyici_kanal"] = False
                        col_all_int["resmi_yonlendirme"] = False
                        continue
                    if "birim_grubu_kodu" in row:
                        v.check_string(row["birim_grubu_kodu"], f"{rpath}.birim_grubu_kodu", pattern=RE_BIRIM_GRUBU)
                    for field in ("onleyici_kanal", "resmi_yonlendirme", "satir_toplam"):
                        if field in row:
                            v.check_suppressible_int(row[field], f"{rpath}.{field}")

                    row_suppressed_count = 0
                    row_inner_all_int = True
                    row_inner_sum = 0
                    for col in ("onleyici_kanal", "resmi_yonlendirme"):
                        cell = row.get(col)
                        if _is_suppression_code(cell):
                            row_suppressed_count += 1
                            col_suppressed[col] += 1
                            row_inner_all_int = False
                            col_all_int[col] = False
                        elif _is_int(cell):
                            row_inner_sum += cell
                            col_sums[col] += cell
                            if 0 < cell < k_threshold:
                                v.error(
                                    f"{rpath}.{col}",
                                    "k_anonimlik_kucuk_hucre",
                                    (
                                        f"Açık küçük hücre tespit edildi: {cell} "
                                        f"(0 < değer < asgari_esik_k={k_threshold}). "
                                        f"'{SUPPRESSED_PRIMARY}' ile bastırılmalıdır."
                                    ),
                                )
                        else:
                            row_inner_all_int = False
                            col_all_int[col] = False

                    satir_toplam = row.get("satir_toplam")
                    if _is_int(satir_toplam):
                        row_totals_sum += satir_toplam
                        if row_suppressed_count == 1:
                            v.error(
                                rpath,
                                "ikincil_bastirma_sizintisi",
                                (
                                    "Satır toplamı açıkken yalnızca 1 iç hücre bastırılmış. "
                                    "Gizli hücre fark alınarak geri hesaplanabilir; ikincil bastırma uygulanmalıdır."
                                ),
                            )
                        elif row_inner_all_int and row_inner_sum != satir_toplam:
                            v.error(
                                rpath,
                                "tutarlilik_toplam",
                                f"Satır iç hücre toplamı ({row_inner_sum}) 'satir_toplam' ({satir_toplam}) değerine eşit değil.",
                            )
                    else:
                        row_totals_all_int = False

                if col_totals_valid:
                    for col in ("onleyici_kanal", "resmi_yonlendirme"):
                        ct = sutun_toplamlari.get(col)
                        if _is_int(ct):
                            if col_suppressed[col] == 1:
                                v.error(
                                    f"$.birim_x_kanal_matrisi.sutun_toplamlari.{col}",
                                    "ikincil_bastirma_sizintisi",
                                    (
                                        f"'{col}' sütun toplamı açıkken yalnızca 1 iç hücre bastırılmış. "
                                        "Gizli hücre sütun toplamından geri hesaplanabilir; ikincil bastırma uygulanmalıdır."
                                    ),
                                )
                            elif col_all_int[col] and col_sums[col] != ct:
                                v.error(
                                    f"$.birim_x_kanal_matrisi.sutun_toplamlari.{col}",
                                    "tutarlilik_toplam",
                                    f"'{col}' sütun hücre toplamı ({col_sums[col]}) sütun toplamına ({ct}) eşit değil.",
                                )

                genel_toplam = matris.get("genel_toplam")
                if _is_int(genel_toplam) and row_totals_all_int and row_totals_sum != genel_toplam:
                    v.error(
                        "$.birim_x_kanal_matrisi.genel_toplam",
                        "tutarlilik_toplam",
                        f"Satır toplamları toplamı ({row_totals_sum}) 'genel_toplam' ({genel_toplam}) değerine eşit değil.",
                    )

    # sla_metrikleri
    sla = data.get("sla_metrikleri")
    sla_keys = (
        "ilk_alindi_bildirimi_is_gunu",
        "on_degerlendirme_is_gunu",
        "arabuluculuk_kapanis_is_gunu",
    )
    if "sla_metrikleri" in data and v.check_object(sla, "$.sla_metrikleri", sla_keys):
        for key in sla_keys:
            if key in sla:
                v.check_duration(sla[key], f"$.sla_metrikleri.{key}")

    # misilleme_ve_guvenlik
    mvg = data.get("misilleme_ve_guvenlik")
    mvg_keys = (
        "izleme_60_gun_tamamlanan",
        "izleme_180_gun_tamamlanan",
        "misilleme_bildirimi_sayisi",
        "gizlilik_ihlali_sayisi",
    )
    if "misilleme_ve_guvenlik" in data and v.check_object(mvg, "$.misilleme_ve_guvenlik", mvg_keys):
        for key in mvg_keys:
            if key in mvg:
                v.check_suppressible_int(mvg[key], f"$.misilleme_ve_guvenlik.{key}")
        misilleme = mvg.get("misilleme_bildirimi_sayisi")
        if _is_int(misilleme) and 0 < misilleme < k_threshold:
            v.error(
                "$.misilleme_ve_guvenlik.misilleme_bildirimi_sayisi",
                "k_anonimlik_kucuk_hucre",
                (
                    f"misilleme_bildirimi_sayisi açık küçük hücre içeriyor: {misilleme} "
                    f"(0 < değer < asgari_esik_k={k_threshold}). '{SUPPRESSED_PRIMARY}' ile bastırılmalıdır."
                ),
            )
        gizlilik_ihlali = mvg.get("gizlilik_ihlali_sayisi")
        if _is_int(gizlilik_ihlali) and gizlilik_ihlali > 0:
            v.warn(
                "$.misilleme_ve_guvenlik.gizlilik_ihlali_sayisi",
                "guvenlik_uyarisi",
                f"Sıfırdan büyük gizlilik ihlali sayısı raporlandı ({gizlilik_ihlali}). Kurumsal inceleme önerilir.",
            )

    # iklim_anketi_ozeti
    iklim = data.get("iklim_anketi_ozeti")
    if "iklim_anketi_ozeti" in data and v.check_object(
        iklim,
        "$.iklim_anketi_ozeti",
        (
            "anket_donemi",
            "katilimci_sayisi",
            "bastirilan_birim_sayisi",
            "ikincil_bastirilan_birim_sayisi",
            "genel_indeks_ortalama",
            "guven_maddesi_q17_ortalama",
            "boyutlar",
        ),
    ):
        if "anket_donemi" in iklim:
            v.check_string(iklim["anket_donemi"], "$.iklim_anketi_ozeti.anket_donemi", min_length=4)
        if "katilimci_sayisi" in iklim:
            v.check_suppressible_int(iklim["katilimci_sayisi"], "$.iklim_anketi_ozeti.katilimci_sayisi")
        for count_key in ("bastirilan_birim_sayisi", "ikincil_bastirilan_birim_sayisi"):
            if count_key in iklim:
                val = iklim[count_key]
                if not _is_int(val):
                    v.error(f"$.iklim_anketi_ozeti.{count_key}", "type", "Tam sayı bekleniyordu.")
                elif val < 0:
                    v.error(f"$.iklim_anketi_ozeti.{count_key}", "minimum", f"Değer >= 0 olmalı (bulunan: {val}).")
        for score_key in ("genel_indeks_ortalama", "guven_maddesi_q17_ortalama"):
            if score_key in iklim:
                v.check_suppressible_number(
                    iklim[score_key],
                    f"$.iklim_anketi_ozeti.{score_key}",
                    minimum=1.0,
                    maximum=5.0,
                    rule_name="bastirilabilir_skor",
                )
        boyutlar = iklim.get("boyutlar")
        if "boyutlar" in iklim:
            if not isinstance(boyutlar, list):
                v.error("$.iklim_anketi_ozeti.boyutlar", "type", "Dizi (array) bekleniyordu.")
            else:
                if len(boyutlar) != 5:
                    v.error(
                        "$.iklim_anketi_ozeti.boyutlar",
                        "items_count",
                        f"boyutlar tam 5 öğe içermelidir (bulunan: {len(boyutlar)}).",
                    )
                seen_dims: set[str] = set()
                req_dim = (
                    "boyut_kodu",
                    "boyut_adi",
                    "ortalama",
                    "medyan",
                    "iqr",
                    "bottom_2_box_yuzde",
                    "cronbach_alfa",
                    "risk_duzeyi",
                )
                for idx, dim in enumerate(boyutlar):
                    dpath = f"$.iklim_anketi_ozeti.boyutlar[{idx}]"
                    if not v.check_object(dim, dpath, req_dim):
                        continue
                    if "boyut_kodu" in dim:
                        if v.check_string(dim["boyut_kodu"], f"{dpath}.boyut_kodu", enum=VALID_BOYUTLAR):
                            code = dim["boyut_kodu"]
                            if code in seen_dims:
                                v.error(
                                    f"{dpath}.boyut_kodu",
                                    "unique_boyut",
                                    f"Tekrarlanan boyut kodu: '{code}'.",
                                )
                            seen_dims.add(code)
                    if "boyut_adi" in dim:
                        v.check_string(dim["boyut_adi"], f"{dpath}.boyut_adi", min_length=3)
                    if "ortalama" in dim:
                        v.check_suppressible_number(
                            dim["ortalama"],
                            f"{dpath}.ortalama",
                            minimum=1.0,
                            maximum=5.0,
                            rule_name="bastirilabilir_skor",
                        )
                    if "medyan" in dim:
                        v.check_suppressible_number(
                            dim["medyan"],
                            f"{dpath}.medyan",
                            minimum=1.0,
                            maximum=5.0,
                            rule_name="bastirilabilir_skor",
                        )
                    if "iqr" in dim:
                        v.check_suppressible_number(
                            dim["iqr"],
                            f"{dpath}.iqr",
                            minimum=0.0,
                            rule_name="bastirilabilir_ondalik",
                        )
                    if "bottom_2_box_yuzde" in dim:
                        v.check_suppressible_number(
                            dim["bottom_2_box_yuzde"],
                            f"{dpath}.bottom_2_box_yuzde",
                            minimum=0.0,
                            maximum=100.0,
                            rule_name="bastirilabilir_oran",
                        )
                    if "cronbach_alfa" in dim:
                        ca = dim["cronbach_alfa"]
                        if ca is not None:
                            if not _is_number(ca):
                                v.error(f"{dpath}.cronbach_alfa", "type", "Sayı veya null bekleniyordu.")
                            elif float(ca) > 1.0:
                                v.error(
                                    f"{dpath}.cronbach_alfa",
                                    "maximum",
                                    f"cronbach_alfa <= 1.0 olmalı (bulunan: {ca}).",
                                )
                    if "risk_duzeyi" in dim:
                        v.check_string(dim["risk_duzeyi"], f"{dpath}.risk_duzeyi", enum=VALID_RISK_DUZEYLERI)
                missing_dims = sorted(VALID_BOYUTLAR - seen_dims)
                if missing_dims:
                    v.error(
                        "$.iklim_anketi_ozeti.boyutlar",
                        "eksik_boyut",
                        f"Eksik boyut kodu/kodları: {', '.join(missing_dims)}.",
                    )

    # yapisal_kok_nedenler
    kok_nedenler = data.get("yapisal_kok_nedenler")
    if "yapisal_kok_nedenler" in data:
        if not isinstance(kok_nedenler, list):
            v.error("$.yapisal_kok_nedenler", "type", "Dizi (array) bekleniyordu.")
        else:
            if len(kok_nedenler) < 1:
                v.error("$.yapisal_kok_nedenler", "minItems", "En az 1 yapısal kök neden bulunmalıdır.")
            for idx, item in enumerate(kok_nedenler):
                kpath = f"$.yapisal_kok_nedenler[{idx}]"
                if not v.check_object(item, kpath, ("kod", "iliskili_eksenler", "baslik", "gozlem_ozeti")):
                    continue
                if "kod" in item:
                    v.check_string(item["kod"], f"{kpath}.kod", pattern=RE_KOK_NEDEN_KOD)
                if "iliskili_eksenler" in item:
                    rel = item["iliskili_eksenler"]
                    if not isinstance(rel, list):
                        v.error(f"{kpath}.iliskili_eksenler", "type", "Dizi (array) bekleniyordu.")
                    else:
                        if len(rel) < 1:
                            v.error(f"{kpath}.iliskili_eksenler", "minItems", "En az 1 ilişkili eksen girilmelidir.")
                        for r_idx, axis in enumerate(rel):
                            v.check_string(
                                axis,
                                f"{kpath}.iliskili_eksenler[{r_idx}]",
                                enum=VALID_EKSENLER,
                            )
                if "baslik" in item:
                    v.check_string(item["baslik"], f"{kpath}.baslik", min_length=3)
                if "gozlem_ozeti" in item:
                    v.check_string(item["gozlem_ozeti"], f"{kpath}.gozlem_ozeti", min_length=10)

    # duzeltici_aksiyonlar
    aksiyonlar = data.get("duzeltici_aksiyonlar")
    if "duzeltici_aksiyonlar" in data:
        if not isinstance(aksiyonlar, list):
            v.error("$.duzeltici_aksiyonlar", "type", "Dizi (array) bekleniyordu.")
        else:
            if len(aksiyonlar) < 1:
                v.error("$.duzeltici_aksiyonlar", "minItems", "En az 1 düzeltici aksiyon bulunmalıdır.")
            for idx, item in enumerate(aksiyonlar):
                apath = f"$.duzeltici_aksiyonlar[{idx}]"
                if not v.check_object(item, apath, ("aksiyon_kodu", "sorumlu_rol", "hedef_donem", "durum", "ozet")):
                    continue
                if "aksiyon_kodu" in item:
                    v.check_string(item["aksiyon_kodu"], f"{apath}.aksiyon_kodu", pattern=RE_AKSIYON_KODU)
                if "sorumlu_rol" in item:
                    v.check_string(item["sorumlu_rol"], f"{apath}.sorumlu_rol", min_length=3)
                if "hedef_donem" in item:
                    v.check_string(item["hedef_donem"], f"{apath}.hedef_donem", pattern=RE_HEDEF_DONEM)
                if "durum" in item:
                    v.check_string(item["durum"], f"{apath}.durum", enum=VALID_AKSIYON_DURUMLARI)
                if "ozet" in item:
                    v.check_string(item["ozet"], f"{apath}.ozet", min_length=10)

    ozet = {
        "rapor_id": data.get("rapor_id") if isinstance(data.get("rapor_id"), str) else None,
        "kurum_kodu": data.get("kurum_kodu") if isinstance(data.get("kurum_kodu"), str) else None,
        "veri_turu": data.get("veri_turu") if isinstance(data.get("veri_turu"), str) else None,
        "akademik_yil": donem.get("akademik_yil") if isinstance(donem, dict) and isinstance(donem.get("akademik_yil"), str) else None,
        "asgari_esik_k": gp.get("asgari_esik_k") if isinstance(gp, dict) and _is_int(gp.get("asgari_esik_k")) else None,
        "eksen_sayisi": len(eksenler) if isinstance(eksenler, list) else 0,
        "boyut_sayisi": (
            len(iklim.get("boyutlar"))
            if isinstance(iklim, dict) and isinstance(iklim.get("boyutlar"), list)
            else 0
        ),
    }

    return {
        "gecerli": len(v.errors) == 0,
        "hata_sayisi": len(v.errors),
        "uyari_sayisi": len(v.warnings),
        "hatalar": v.errors,
        "uyarilar": v.warnings,
        "ozet": ozet,
    }


def load_json_file(json_path: Path) -> Any:
    if not json_path.exists():
        raise FileNotFoundError(f"JSON dosyası bulunamadı: {json_path}")
    text = json_path.read_text(encoding="utf-8-sig")
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Geçersiz JSON sözdizimi (satır {exc.lineno}, sütun {exc.colno}): {exc.msg}") from exc


def render_text(result: dict[str, Any], dosya: str) -> str:
    status = "GEÇERLİ" if result["gecerli"] else "GEÇERSİZ"
    lines = [
        f"Şeffaflık Raporu Doğrulama Sonucu: {status}",
        f"Dosya: {dosya}",
        f"Hata sayısı: {result['hata_sayisi']} | Uyarı sayısı: {result['uyari_sayisi']}",
    ]
    ozet = result.get("ozet") or {}
    if ozet.get("rapor_id"):
        lines.append(
            f"Rapor: {ozet['rapor_id']} | Kurum: {ozet.get('kurum_kodu') or '—'} | "
            f"Dönem: {ozet.get('akademik_yil') or '—'} | asgari_esik_k: {ozet.get('asgari_esik_k')}"
        )
    if result["hatalar"]:
        lines.append("")
        lines.append("Hatalar:")
        for err in result["hatalar"]:
            lines.append(f"  - [{err['kural']}] {err['yol']}: {err['mesaj']}")
    if result["uyarilar"]:
        lines.append("")
        lines.append("Uyarılar:")
        for warn in result["uyarilar"]:
            lines.append(f"  - [{warn['kural']}] {warn['yol']}: {warn['mesaj']}")
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Yıllık anonim şeffaflık raporu JSON dosyasını şema ve k-anonimlik kurallarına göre doğrular."
    )
    parser.add_argument(
        "json_path",
        type=Path,
        help="Doğrulanacak şeffaflık raporu JSON dosyasının yolu.",
    )
    parser.add_argument(
        "--format",
        dest="output_format",
        choices=("text", "json"),
        default="text",
        help="Çıktı biçimi (varsayılan: text).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)
    try:
        data = load_json_file(args.json_path)
    except Exception as exc:
        err_result = {
            "dosya": str(args.json_path),
            "gecerli": False,
            "hata_sayisi": 1,
            "uyari_sayisi": 0,
            "hatalar": [{"yol": "$", "kural": "dosya_veya_json", "mesaj": str(exc)}],
            "uyarilar": [],
            "ozet": {},
        }
        if args.output_format == "json":
            print(json.dumps(err_result, ensure_ascii=False, indent=2))
        else:
            print(f"HATA: {exc}", file=sys.stderr)
        return 1

    result = validate_report(data)
    result["dosya"] = str(args.json_path)

    if args.output_format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result, str(args.json_path)), end="")

    return 0 if result["gecerli"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
