#!/usr/bin/env python3
"""
akademik-ayna açık veri çekici aracı (MIT Lisansı).

Copyright (c) 2026 Bahattin Yunus Çetin ve akademik-ayna katkıcıları

Sıfır bağımlılıkla (yalnızca Python 3.10+ standart kütüphanesi) birincil açık
bilim kaynaklarından doğrulanmış, PII'dan arındırılmış ve deterministik sıralı
CSV veri setleri çeker:

1. OpenAlex Works API -> `akademik_literatur_openalex.csv`
2. OpenAlex Group-By API -> `literatur_yillik_trend_openalex.csv` (2000-2026)
3. Europe PMC / PubMed API -> `pubmed_akademik_mobbing.csv`
4. OpenAlex Institutions API -> `turkiye_universiteleri_acik_envanter.csv`
   (29 doğrulanmış .edu.tr politika denetimli üniversiteyle zenginleştirilmiş)
5. Çekim üstverisi -> `veri_cekme_ozeti.json`

Kullanım:
    python veri-setleri/acik_veri_cekici.py --target all
    python veri-setleri/acik_veri_cekici.py --target openalex_trends --dry-run
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
OPENALEX_WORKS_CSV = HERE / "akademik_literatur_openalex.csv"
TREND_CSV = HERE / "literatur_yillik_trend_openalex.csv"
EUROPEPMC_CSV = HERE / "pubmed_akademik_mobbing.csv"
INSTITUTIONS_CSV = HERE / "turkiye_universiteleri_acik_envanter.csv"
SUMMARY_JSON = HERE / "veri_cekme_ozeti.json"

USER_AGENT = "akademik-ayna/5.0 (https://github.com/bahattinyunus/akademik-ayna)"

# kontroller.py ile uyumlu PII desenleri
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")
PHONE_RE = re.compile(r"(?<!\w)(?:\+90[\s-]?)?0?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)")
LANDLINE_RE = re.compile(
    r"(?<!\w)(?:\+90[\s-]?)?\(0?[234]\d{2}\)[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\w)"
)
TCKN_RE = re.compile(r"(?<!\d)([1-9]\d{10})(?!\d)")
URL_PREFIX_RE = re.compile(r"^https?://", re.IGNORECASE)
WS_RE = re.compile(r"\s+")

# Sıkı ilgililik filtresi (akademik/işyeri mobbing ve zorbalık)
RELEVANCE_TERMS = (
    "mobbing",
    "bullying",
    "bully",
    "harassment",
    "yıldırma",
    "yildirma",
    "zorbalık",
    "zorbalik",
    "psikolojik taciz",
    "psikolojik şiddet",
    "psikolojik siddet",
    "incivility",
    "mistreatment",
    "abuse",
    "ostracism",
    "intimidation",
    "abusive supervision",
    "workplace aggression",
    "psychological terror",
    "psychological violence",
    "quiet quitting",
    "toxic academia",
    "academic violence",
)

# Biyoloji / hayvan davranışı / ilgisiz gürültü terimleri
EXCLUDE_TERMS = (
    "bird",
    "birds",
    "avian",
    "predator",
    "predators",
    "predation",
    "owl",
    "owls",
    "corvid",
    "corvids",
    "crow",
    "crows",
    "raven",
    "magpie",
    "jay",
    "nest",
    "nests",
    "nesting",
    "primate",
    "primates",
    "monkey",
    "monkeys",
    "chimpanzee",
    "macaque",
    "baboon",
    "meerkat",
    "squirrel",
    "chipmunk",
    "fish",
    "fishes",
    "insect",
    "insects",
    "ant ",
    "ants ",
    "bee ",
    "bees ",
    "wasp",
    "beetle",
    "spider",
    "alarm call",
    "alarm calls",
    "anti-predator",
    "antipredator",
    "brood parasite",
    "cuckoo",
    "falcon",
    "hawk",
    "eagle",
    "songbird",
    "passerine",
    "rodent",
    "bat ",
    "bats ",
    "dolphin",
    "whale",
    "feline",
    "canine",
    "mobbing call",
    "mobbing behavior in",
    "mobbing behaviour in",
    "mobbing response",
    "mobbing display",
)

EXCLUDE_WORD_RE = re.compile(
    r"\b("
    r"avian|bird|birds|predator|predators|predation|owl|owls|corvid|corvids|crow|crows|"
    r"raven|ravens|magpie|magpies|nest|nests|nesting|primate|primates|monkey|monkeys|"
    r"chimpanzee|macaque|baboon|meerkat|squirrel|chipmunk|fish|fishes|insect|insects|"
    r"ants|bees|wasp|beetle|spider|cuckoo|falcon|hawk|eagle|songbird|passerine|"
    r"rodent|bats|dolphin|whale|feline|canine|starling|sparrow|gull|chickadee|titmouse|"
    r"blackbird|robin|thrush|warbler|swallow|woodpecker|parrot|hyena|lion|wolf|bear|"
    r"mobbing call|mobbing calls|anti-predator|antipredator|brood parasite|"
    r"mobbing response|mobbing display"
    r")\b",
    re.IGNORECASE,
)

# 29 doğrulanmış .edu.tr politika denetimli Türkiye üniversitesi
VERIFIED_UNIVERSITY_POLICIES: dict[str, dict[str, str]] = {
    # Mevcut 17 kurum
    "ankara.edu.tr": {
        "kurum_adi": "Ankara Üniversitesi",
        "sehir": "Ankara",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Mobbinge Karşı Destek Birimi ve Birim Kurulu",
    },
    "gtu.edu.tr": {
        "kurum_adi": "Gebze Teknik Üniversitesi",
        "sehir": "Kocaeli",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Taciz ile Mücadele Birimi (Alt/Üst Kurul)",
    },
    "pau.edu.tr": {
        "kurum_adi": "Pamukkale Üniversitesi",
        "sehir": "Denizli",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacize (Mobbinge) Karşı Destek Birimi",
    },
    "deu.edu.tr": {
        "kurum_adi": "Dokuz Eylül Üniversitesi",
        "sehir": "İzmir",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Mobbing Birimi (Hukuk Müşavirliği sekreteryası)",
    },
    "marmara.edu.tr": {
        "kurum_adi": "Marmara Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Yıldırma (Mobbing) İnceleme ve Değerlendirme Komisyonu",
    },
    "istanbul.edu.tr": {
        "kurum_adi": "İstanbul Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Taciz (Mobbing) İnceleme Kurulu",
    },
    "itu.edu.tr": {
        "kurum_adi": "İstanbul Teknik Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizle (Mobbing) Mücadele, Değerlendirme ve Önleme Kurulu",
    },
    "gumushane.edu.tr": {
        "kurum_adi": "Gümüşhane Üniversitesi",
        "sehir": "Gümüşhane",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizle (Mobbing) Mücadele ve Önleme Kurulu",
    },
    "ozyegin.edu.tr": {
        "kurum_adi": "Özyeğin Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S4",
        "politika_birim_adi": "Esenlik ve Eşitlik Ofisi (EEO / WEO)",
    },
    "khas.edu.tr": {
        "kurum_adi": "Kadir Has Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "CİTÖB ve Taciz ve Ayrımcılığı Önleme Politikası",
    },
    "ku.edu.tr": {
        "kurum_adi": "Koç Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "Etik Davranış İlkeleri, Etik Hattı ve Cinsel Şiddet/Taciz Yönergesi",
    },
    "boun.edu.tr": {
        "kurum_adi": "Boğaziçi Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "CİTÖK (Cinsel Tacizi Önleme Koordinatörlüğü)",
    },
    "metu.edu.tr": {
        "kurum_adi": "Orta Doğu Teknik Üniversitesi",
        "sehir": "Ankara",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "CİTÖB (Toplumsal Cinsiyet Eşitliği ve Cinsel Tacizi Önleme Birimi)",
    },
    "bilkent.edu.tr": {
        "kurum_adi": "Bilkent Üniversitesi",
        "sehir": "Ankara",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "SHARP, Daimi Komiteler ve Araştırma Etik Kurulları",
    },
    "hacettepe.edu.tr": {
        "kurum_adi": "Hacettepe Üniversitesi",
        "sehir": "Ankara",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "Cinsel Tacize/Saldırıya Karşı Koruma ve Destek Komisyonu + PDB",
    },
    "ege.edu.tr": {
        "kurum_adi": "Ege Üniversitesi",
        "sehir": "İzmir",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "Cinsel Tacizi Önleme Koordinatörlüğü, PDB Eğitim ve TİS Hükümleri",
    },
    "sabanciuniv.edu": {
        "kurum_adi": "Sabancı Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "Cinsel Tacize Karşı Önlem ve Destek Komitesi + BAGEM",
    },
    # Yeni doğrulanan 12 kurum
    "cu.edu.tr": {
        "kurum_adi": "Çukurova Üniversitesi",
        "sehir": "Adana",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizle (Mobbing) Mücadele Kurulu",
    },
    "omu.edu.tr": {
        "kurum_adi": "Ondokuz Mayıs Üniversitesi",
        "sehir": "Samsun",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizle (Mobbing) Mücadele Kurulu",
    },
    "bilecik.edu.tr": {
        "kurum_adi": "Bilecik Şeyh Edebali Üniversitesi",
        "sehir": "Bilecik",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Taciz (Mobbing) Birimi",
    },
    "igdir.edu.tr": {
        "kurum_adi": "Iğdır Üniversitesi",
        "sehir": "Iğdır",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizle Mücadele Kurulu",
    },
    "mersin.edu.tr": {
        "kurum_adi": "Mersin Üniversitesi",
        "sehir": "Mersin",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacizi (Mobbing) Önleme Kurulu ve İnceleme Birimi",
    },
    "inonu.edu.tr": {
        "kurum_adi": "İnönü Üniversitesi",
        "sehir": "Malatya",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Mobbing Komisyonu",
    },
    "gsu.edu.tr": {
        "kurum_adi": "Galatasaray Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Taciz ve Tacize Karşı Destek Birimi",
    },
    "istinye.edu.tr": {
        "kurum_adi": "İstinye Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Psikolojik Tacize, Mobbinge, Cinsel Tacize ve Cinsel Saldırıya Karşı Destek Birimi",
    },
    "ihu.edu.tr": {
        "kurum_adi": "İbn Haldun Üniversitesi",
        "sehir": "İstanbul",
        "kurum_turu": "vakif",
        "politika_duzeyi": "S3",
        "politika_birim_adi": "Mobbing ve Tacizi Önleme Kurulu",
    },
    "ktu.edu.tr": {
        "kurum_adi": "Karadeniz Teknik Üniversitesi",
        "sehir": "Trabzon",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "İnsan Kaynakları Yönergesi Hükümleri ve Memur Akademisi Eğitimleri",
    },
    "erciyes.edu.tr": {
        "kurum_adi": "Erciyes Üniversitesi",
        "sehir": "Kayseri",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "İSG Uygulama Yönergesi Psikososyal Risk ve Mobbing Önlemleri",
    },
    "atauni.edu.tr": {
        "kurum_adi": "Atatürk Üniversitesi",
        "sehir": "Erzurum",
        "kurum_turu": "devlet",
        "politika_duzeyi": "S2",
        "politika_birim_adi": "İSG Yönergesi Psikososyal Risk, Mobbing ve Tacizle Mücadele Hükümleri",
    },
}

# Yaygın Türkiye vakıf üniversitesi anahtar kelimeleri / alan adları (OpenAlex otomatik tür tespiti için)
FOUNDATION_DOMAIN_HINTS = {
    "koc.edu.tr",
    "ku.edu.tr",
    "sabanciuniv.edu",
    "bilkent.edu.tr",
    "ozyegin.edu.tr",
    "khas.edu.tr",
    "baskent.edu.tr",
    "yeditepe.edu.tr",
    "bau.edu.tr",
    "bilgi.edu.tr",
    "medipol.edu.tr",
    "acibadem.edu.tr",
    "etu.edu.tr",
    "tedu.edu.tr",
    "atilim.edu.tr",
    "cankaya.edu.tr",
    "yasar.edu.tr",
    "ieu.edu.tr",
    "maltepe.edu.tr",
    "aydin.edu.tr",
    "okan.edu.tr",
    "iku.edu.tr",
    "istinye.edu.tr",
    "ihu.edu.tr",
    "isikun.edu.tr",
    "ticaret.edu.tr",
    "fatihsultan.edu.tr",
    "fsm.edu.tr",
    "arel.edu.tr",
    "altinbas.edu.tr",
    "uskudar.edu.tr",
    "nisantasi.edu.tr",
    "biruni.edu.tr",
    "beun.edu.tr",
    "bezmialem.edu.tr",
    "yeditepe.edu.tr",
    "halic.edu.tr",
    "beykent.edu.tr",
    "toros.edu.tr",
    "cag.edu.tr",
    "ufuk.edu.tr",
    "lokmanhekim.edu.tr",
    "ostimteknik.edu.tr",
    "ankara.edu.tr",
    "gelisim.edu.tr",
    "esenyurt.edu.tr",
    "rumeli.edu.tr",
    "fenerbahce.edu.tr",
    "topkapi.edu.tr",
    "atlas.edu.tr",
    "kto.edu.tr",
    "karatay.edu.tr",
    "hasankalyoncu.edu.tr",
    "hku.edu.tr",
    "sanko.edu.tr",
    "ted.edu.tr",
    "tedu.edu.tr",
    "pirireis.edu.tr",
    "mef.edu.tr",
    "dogus.edu.tr",
    "kent.edu.tr",
    "demiroglu.edu.tr",
    "ayvansaray.edu.tr",
    "mudanya.edu.tr",
    "antalya.edu.tr",
    "bilim.edu.tr",
    "izmir.edu.tr",
    "kapadokya.edu.tr",
    "avrasya.edu.tr",
    "kuzeykibris.edu.tr",
}
# Yanlış eklenen devlet üniversitesini çıkar
FOUNDATION_DOMAIN_HINTS.discard("ankara.edu.tr")
FOUNDATION_DOMAIN_HINTS.discard("beun.edu.tr")
FOUNDATION_DOMAIN_HINTS.discard("izmir.edu.tr")


def is_valid_tckn(number: str) -> bool:
    if len(number) != 11 or not number.isdigit() or number[0] == "0":
        return False
    digits = [int(ch) for ch in number]
    odd_sum = sum(digits[0:9:2])
    even_sum = sum(digits[1:8:2])
    d10 = ((odd_sum * 7) - even_sum) % 10
    d11 = sum(digits[0:10]) % 10
    return digits[9] == d10 and digits[10] == d11


def sanitize_text(value: Any, max_len: int = 400) -> str:
    """Satır sonlarını temizler, PII desenlerini maskeler ve uzunluğu sınırlar."""
    if value is None:
        return ""
    text = str(value)
    text = text.replace("\r", " ").replace("\n", " ").replace("\t", " ")
    # HTML etiketlerini temizle (Europe PMC başlıklarında <i>, <sub> olabilir)
    text = re.sub(r"<[^>]+>", "", text)
    text = WS_RE.sub(" ", text).strip()
    # PII maskeleme
    text = EMAIL_RE.sub("[eposta-maskelendi]", text)
    text = PHONE_RE.sub("[tel-maskelendi]", text)
    text = LANDLINE_RE.sub("[tel-maskelendi]", text)

    def _mask_tckn(match: re.Match[str]) -> str:
        cand = match.group(1)
        return "[no-maskelendi]" if is_valid_tckn(cand) else cand

    text = TCKN_RE.sub(_mask_tckn, text)
    # Ham http(s):// URL'lerini kaldır
    text = re.sub(r"https?://\S+", "", text)
    text = WS_RE.sub(" ", text).strip()
    if max_len and len(text) > max_len:
        text = text[: max_len - 1].rstrip() + "…"
    return text


def normalize_openalex_id(raw: Any) -> str:
    text = str(raw or "").strip()
    text = re.sub(r"^https?://(?:www\.)?openalex\.org/", "", text, flags=re.IGNORECASE)
    return text.strip("/ ")


def normalize_doi(raw: Any) -> str:
    text = str(raw or "").strip()
    text = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", text, flags=re.IGNORECASE)
    text = text.strip().rstrip(".")
    # DOI içinde geçerli 11 haneli TCKN sağlama toplamı oluşursa güvenli tarafta temizle
    for m in TCKN_RE.finditer(text):
        if is_valid_tckn(m.group(1)):
            return ""
    return text


def normalize_ror_id(raw: Any) -> str:
    text = str(raw or "").strip()
    text = re.sub(r"^https?://(?:www\.)?ror\.org/", "", text, flags=re.IGNORECASE)
    return text.strip("/ ")


def extract_domain(raw_url: Any) -> str:
    text = str(raw_url or "").strip()
    if not text:
        return ""
    if not URL_PREFIX_RE.match(text):
        text = "https://" + text
    try:
        parsed = urllib.parse.urlsplit(text)
    except ValueError:
        return ""
    host = (parsed.hostname or "").lower().rstrip(".")
    if host.startswith("www."):
        host = host[4:]
    return host


def is_relevant_academic_mobbing(title: str, topic: str = "", context: str = "") -> bool:
    """Biyolojik/hayvan mobbing gürültüsünü eleyerek akademik/işyeri ilgililiğini doğrular."""
    title_l = title.lower()
    combined = f"{title} {topic} {context}".lower()
    if not title_l.strip():
        return False
    # Başlık veya konu hayvan/biyoloji terimi içeriyorsa ele
    if EXCLUDE_WORD_RE.search(title_l) or EXCLUDE_WORD_RE.search(topic.lower()):
        return False
    for bad in ("ethology", "ornithology", "animal behavior", "animal behaviour", "behavioral ecology", "zoology"):
        if bad in combined:
            return False
    # Başlıkta veya birincil konuda en az bir mobbing/zorbalık/taciz terimi olmalı
    has_term_title = any(term in title_l for term in RELEVANCE_TERMS)
    has_term_topic = any(term in topic.lower() for term in RELEVANCE_TERMS)
    if not (has_term_title or has_term_topic):
        return False
    # Akademik / işyeri / tıp / yükseköğretim bağlamı (tek başına "abuse" veya "harassment" için ek koruma)
    academic_ctx = (
        "university",
        "universit",
        "academic",
        "academi",
        "faculty",
        "professor",
        "higher education",
        "college",
        "campus",
        "graduate",
        "doctoral",
        "phd",
        "student",
        "scholar",
        "researcher",
        "residency",
        "resident",
        "medical",
        "nursing",
        "hospital",
        "physician",
        "clinic",
        "akademisyen",
        "öğretim",
        "ogretim",
        "araştırma görevlisi",
        "arastirma gorevlisi",
        "lisansüstü",
        "doktora",
        "öğrenci",
        "ogrenci",
        "asistan",
        "hekim",
        "hemşire",
        "yükseköğretim",
        "yuksekogretim",
        "workplace",
        "occupational",
        "employee",
        "staff",
        "teacher",
        "school",
        "education",
    )
    if "mobbing" in title_l or "bullying" in title_l or "yıldırma" in title_l or "yildirma" in title_l:
        return True
    return any(ctx in combined for ctx in academic_ctx)


def fetch_json(url: str, timeout: int = 20, retries: int = 4) -> dict[str, Any]:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw)
        except urllib.error.HTTPError as exc:
            last_err = exc
            if attempt < retries:
                retry_after = exc.headers.get("Retry-After") if exc.headers else None
                if retry_after and retry_after.isdigit():
                    wait = min(30.0, float(retry_after) + 0.5)
                elif exc.code == 429:
                    wait = min(30.0, 3.0 * (2 ** (attempt - 1)))
                else:
                    wait = 1.5 * attempt
                time.sleep(wait)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
    raise RuntimeError(f"API istegi basarisiz ({url}): {last_err}")


def parse_openalex_work(item: dict[str, Any], category: str) -> dict[str, Any] | None:
    oa_id = normalize_openalex_id(item.get("id"))
    if not oa_id:
        return None
    title = sanitize_text(item.get("title") or item.get("display_name") or "", max_len=280)
    primary_topic_obj = item.get("primary_topic") or {}
    topic = sanitize_text(primary_topic_obj.get("display_name") or "", max_len=120)
    subfield = sanitize_text((primary_topic_obj.get("subfield") or {}).get("display_name") or "", max_len=100)
    field = sanitize_text((primary_topic_obj.get("field") or {}).get("display_name") or "", max_len=100)

    if not is_relevant_academic_mobbing(title, topic, f"{subfield} {field}"):
        return None

    primary_loc = item.get("primary_location") or {}
    source_obj = primary_loc.get("source") or {}
    journal = sanitize_text(source_obj.get("display_name") or "", max_len=160)

    # Ülke kodları
    countries: set[str] = set()
    for auth in item.get("authorships") or []:
        for cc in auth.get("countries") or []:
            if cc and isinstance(cc, str) and len(cc) == 2:
                countries.add(cc.upper())
        for inst in auth.get("institutions") or []:
            cc = inst.get("country_code")
            if cc and isinstance(cc, str) and len(cc) == 2:
                countries.add(cc.upper())

    year_raw = item.get("publication_year")
    try:
        year = int(year_raw)
    except (TypeError, ValueError):
        return None
    if year < 1985 or year > 2027:
        return None

    cited_raw = item.get("cited_by_count")
    try:
        cited = max(0, int(cited_raw))
    except (TypeError, ValueError):
        cited = 0

    oa_info = item.get("open_access") or {}
    is_oa = bool(oa_info.get("is_oa"))

    doi = normalize_doi(item.get("doi"))
    lang = sanitize_text(item.get("language") or "", max_len=10).lower()
    wtype = sanitize_text(item.get("type") or "", max_len=40).lower()

    return {
        "openalex_id": oa_id,
        "doi": doi,
        "yil": year,
        "baslik": title,
        "dergi_veya_kaynak": journal or "—",
        "tur": wtype or "article",
        "dil": lang or "—",
        "acik_erisim": "evet" if is_oa else "hayir",
        "atif_sayisi": cited,
        "ulke_kodlari": ";".join(sorted(countries)) if countries else "—",
        "birincil_konu": topic or field or "—",
        "kategori": category,
    }


def fetch_openalex_works(timeout: int = 25, max_total: int = 380) -> list[dict[str, Any]]:
    # 429 hiz sinirini asmamak icin OR ile birlestirilmis az sayida genis sorgu
    queries: list[tuple[str, str, str, str, int]] = [
        (
            "turkiye_yuksekogretim",
            '"academic mobbing" OR ("mobbing" AND (university OR academic OR akademisyen OR universite OR ogretim)) OR ("workplace bullying" AND "higher education")',
            "authorships.institutions.country_code:TR",
            "cited_by_count:desc",
            200,
        ),
        (
            "turkiye_yuksekogretim",
            'mobbing (university OR akademisyen OR universite)',
            "authorships.institutions.country_code:TR,publication_year:2020-2026",
            "publication_year:desc",
            150,
        ),
        (
            "kuresel_karsilastirma",
            '"academic mobbing" OR "workplace bullying in higher education" OR "workplace bullying in academia" OR "bullying in academia" OR "graduate student bullying"',
            "cited_by_count:>3",
            "cited_by_count:desc",
            200,
        ),
        (
            "tip_saglik_asistan",
            '("medical residency" AND bullying) OR ("resident physicians" AND mobbing) OR ("nursing faculty" AND mobbing) OR ("academic medicine" AND bullying)',
            "",
            "cited_by_count:desc",
            150,
        ),
    ]

    select_fields = (
        "id,doi,publication_year,title,display_name,primary_topic,"
        "primary_location,authorships,cited_by_count,open_access,language,type"
    )
    by_oa_id: dict[str, dict[str, Any]] = {}
    seen_dois: set[str] = set()

    for kategori, search, flt, sort_by, per_page in queries:
        params: dict[str, str] = {
            "search": search,
            "sort": sort_by,
            "per-page": str(per_page),
            "select": select_fields,
        }
        if flt:
            params["filter"] = flt
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        data = fetch_json(url, timeout=timeout)
        for item in data.get("results") or []:
            parsed = parse_openalex_work(item, kategori)
            if parsed is None:
                continue
            oid = parsed["openalex_id"]
            doi_key = parsed["doi"].lower() if parsed["doi"] else ""
            if oid in by_oa_id:
                continue
            if doi_key and doi_key in seen_dois:
                continue
            by_oa_id[oid] = parsed
            if doi_key:
                seen_dois.add(doi_key)
        time.sleep(1.2)

    # Dengeli kategori seçimi: her kategoride en yüksek atıf + güncellik
    records = sorted(
        by_oa_id.values(),
        key=lambda r: (-r["atif_sayisi"], -r["yil"], r["openalex_id"]),
    )
    if len(records) > max_total:
        # Türkiye ve Tıp öncelikli koruma, kalanı küresel
        tr = [r for r in records if r["kategori"] == "turkiye_yuksekogretim"]
        tip = [r for r in records if r["kategori"] == "tip_saglik_asistan"]
        glb = [r for r in records if r["kategori"] == "kuresel_karsilastirma"]
        selected: list[dict[str, Any]] = []
        selected.extend(tr[:180])
        selected.extend(tip[:90])
        remaining = max_total - len(selected)
        selected.extend(glb[: max(0, remaining)])
        # Eksik kalan varsa diğer havuzdan doldur
        used = {r["openalex_id"] for r in selected}
        for r in records:
            if len(selected) >= max_total:
                break
            if r["openalex_id"] not in used:
                selected.append(r)
                used.add(r["openalex_id"])
        records = sorted(
            selected,
            key=lambda r: (-r["atif_sayisi"], -r["yil"], r["openalex_id"]),
        )
    return records


def fetch_openalex_trends(timeout: int = 20) -> list[dict[str, Any]]:
    series_defs = [
        (
            "kuresel_akademik_mobbing",
            '"academic mobbing" OR "workplace bullying in higher education" OR "workplace bullying in academia"',
            "publication_year:2000-2026",
        ),
        (
            "turkiye_mobbing_genel",
            "mobbing",
            "authorships.institutions.country_code:TR,publication_year:2000-2026",
        ),
        (
            "turkiye_akademik_mobbing",
            "mobbing (university OR academic OR akademisyen OR universite)",
            "authorships.institutions.country_code:TR,publication_year:2000-2026",
        ),
        (
            "tip_egitimi_zorbalik",
            '"medical residency" bullying OR "resident physicians" mobbing OR "academic medicine" bullying',
            "publication_year:2000-2026",
        ),
    ]
    years = list(range(2000, 2027))
    table: dict[int, dict[str, int]] = {
        y: {
            "yil": y,
            "kuresel_akademik_mobbing": 0,
            "turkiye_mobbing_genel": 0,
            "turkiye_akademik_mobbing": 0,
            "tip_egitimi_zorbalik": 0,
        }
        for y in years
    }
    for col, search, flt in series_defs:
        params = {
            "search": search,
            "filter": flt,
            "group_by": "publication_year",
        }
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        data = fetch_json(url, timeout=timeout)
        for entry in data.get("group_by") or []:
            key = entry.get("key")
            count = entry.get("count", 0)
            try:
                y = int(key)
                c = max(0, int(count))
            except (TypeError, ValueError):
                continue
            if y in table:
                table[y][col] = c
        time.sleep(1.2)

    return [table[y] for y in years]


def parse_europepmc_item(item: dict[str, Any], kapsam: str) -> dict[str, Any] | None:
    pmid = re.sub(r"\D+", "", str(item.get("pmid") or ""))
    if not pmid:
        return None
    if len(pmid) == 11 and is_valid_tckn(pmid):
        return None
    title = sanitize_text(item.get("title") or "", max_len=280)
    journal = sanitize_text(item.get("journalTitle") or item.get("journalInfo", {}).get("journal", {}).get("title") or "", max_len=160)
    if not is_relevant_academic_mobbing(title, journal, kapsam):
        return None
    try:
        year = int(item.get("pubYear"))
    except (TypeError, ValueError):
        return None
    if year < 1990 or year > 2027:
        return None
    try:
        cited = max(0, int(item.get("citedByCount") or 0))
    except (TypeError, ValueError):
        cited = 0
    pmcid = sanitize_text(item.get("pmcid") or "", max_len=30)
    doi = normalize_doi(item.get("doi"))
    is_oa = str(item.get("isOpenAccess") or "").upper() == "Y"
    return {
        "pmid": pmid,
        "pmcid": pmcid or "—",
        "doi": doi,
        "yil": year,
        "baslik": title,
        "dergi": journal or "—",
        "acik_erisim": "evet" if is_oa else "hayir",
        "atif_sayisi": cited,
        "kapsam": kapsam,
    }


def fetch_europepmc(timeout: int = 20, max_total: int = 160) -> list[dict[str, Any]]:
    queries = [
        (
            "turkiye_saglik_akademi",
            '(mobbing OR "workplace bullying") AND (university OR academic OR faculty OR residency OR resident OR nursing) AND Turkey',
            100,
        ),
        (
            "kuresel_tip_akademi",
            '("workplace bullying" OR mobbing) AND ("medical residency" OR "resident physicians" OR "academic medicine" OR "nursing faculty")',
            100,
        ),
    ]
    by_pmid: dict[str, dict[str, Any]] = {}
    seen_dois: set[str] = set()
    for kapsam, query, page_size in queries:
        params = {
            "query": query,
            "format": "json",
            "pageSize": str(page_size),
            "sort": "CITED desc",
        }
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urllib.parse.urlencode(params)
        data = fetch_json(url, timeout=timeout)
        results = (data.get("resultList") or {}).get("result") or []
        for item in results:
            parsed = parse_europepmc_item(item, kapsam)
            if parsed is None:
                continue
            pmid = parsed["pmid"]
            doi_key = parsed["doi"].lower() if parsed["doi"] else ""
            if pmid in by_pmid:
                continue
            if doi_key and doi_key in seen_dois:
                continue
            by_pmid[pmid] = parsed
            if doi_key:
                seen_dois.add(doi_key)
        time.sleep(0.25)

    records = sorted(
        by_pmid.values(),
        key=lambda r: (-r["atif_sayisi"], -r["yil"], r["pmid"]),
    )
    return records[:max_total]


def _canonical_domain_key(domain: str) -> str:
    d = domain.lower().strip()
    if d.startswith("www."):
        d = d[4:]
    if d in VERIFIED_UNIVERSITY_POLICIES:
        return d
    # Alt alan adı eşleştirmesi (ör. web.itu.edu.tr -> itu.edu.tr)
    for known in VERIFIED_UNIVERSITY_POLICIES:
        if d.endswith("." + known):
            return known
    return d


def fetch_turkish_institutions(timeout: int = 20) -> list[dict[str, Any]]:
    all_raw: list[dict[str, Any]] = []
    for page in (1, 2, 3):
        params = {
            "filter": "country_code:TR,type:education",
            "sort": "cited_by_count:desc",
            "per-page": "200",
            "page": str(page),
        }
        url = "https://api.openalex.org/institutions?" + urllib.parse.urlencode(params)
        data = fetch_json(url, timeout=timeout)
        results = data.get("results") or []
        if not results:
            break
        all_raw.extend(results)
        if len(results) < 200:
            break
        time.sleep(1.2)

    rows_by_domain: dict[str, dict[str, Any]] = {}
    extra_rows: list[dict[str, Any]] = []
    seen_oa_ids: set[str] = set()

    for inst in all_raw:
        oa_id = normalize_openalex_id(inst.get("id"))
        if not oa_id or oa_id in seen_oa_ids:
            continue
        seen_oa_ids.add(oa_id)

        raw_domain = extract_domain(inst.get("homepage_url"))
        domain = _canonical_domain_key(raw_domain)
        # Yalnızca üniversite / yükseköğretim kurumlarını al; lise/kolej gibi kayıtları ayıkla
        name = sanitize_text(inst.get("display_name") or "", max_len=160)
        name_l = name.lower()
        is_verified = domain in VERIFIED_UNIVERSITY_POLICIES
        if not is_verified and any(
            bad in name_l for bad in ("high school", "lycee", "lycée", "college ", "academy of")
        ) and "university" not in name_l and "üniversite" not in name_l and "universite" not in name_l:
            continue

        geo = inst.get("geo") or {}
        city = sanitize_text(geo.get("city") or "", max_len=60) or "—"
        ror_id = normalize_ror_id(inst.get("ror"))
        try:
            works_count = max(0, int(inst.get("works_count") or 0))
        except (TypeError, ValueError):
            works_count = 0
        try:
            cited_count = max(0, int(inst.get("cited_by_count") or 0))
        except (TypeError, ValueError):
            cited_count = 0

        policy = VERIFIED_UNIVERSITY_POLICIES.get(domain)
        if policy:
            row = {
                "openalex_kurum_id": oa_id,
                "ror_id": ror_id or "—",
                "kurum_adi": policy["kurum_adi"],
                "sehir": policy["sehir"],
                "kurum_turu": policy["kurum_turu"],
                "alan_adi": domain,
                "yayin_sayisi": works_count,
                "atif_sayisi": cited_count,
                "politika_duzeyi": policy["politika_duzeyi"],
                "politika_birim_adi": policy["politika_birim_adi"],
                "denetim_durumu": "dogrulandi_edu_tr",
            }
            if domain not in rows_by_domain or row["atif_sayisi"] > rows_by_domain[domain]["atif_sayisi"]:
                rows_by_domain[domain] = row
        else:
            kurum_turu = "vakif" if domain in FOUNDATION_DOMAIN_HINTS else "devlet_veya_belirtilmedi"
            extra_rows.append(
                {
                    "openalex_kurum_id": oa_id,
                    "ror_id": ror_id or "—",
                    "kurum_adi": name,
                    "sehir": city,
                    "kurum_turu": kurum_turu,
                    "alan_adi": domain or "—",
                    "yayin_sayisi": works_count,
                    "atif_sayisi": cited_count,
                    "politika_duzeyi": "taranmadi",
                    "politika_birim_adi": "—",
                    "denetim_durumu": "acik_kayit_taranmadi",
                }
            )

    # OpenAlex'te domain eşleşmesiyle yakalanmayan doğrulanmış kurumları ekle
    for domain, policy in VERIFIED_UNIVERSITY_POLICIES.items():
        if domain not in rows_by_domain:
            rows_by_domain[domain] = {
                "openalex_kurum_id": "—",
                "ror_id": "—",
                "kurum_adi": policy["kurum_adi"],
                "sehir": policy["sehir"],
                "kurum_turu": policy["kurum_turu"],
                "alan_adi": domain,
                "yayin_sayisi": 0,
                "atif_sayisi": 0,
                "politika_duzeyi": policy["politika_duzeyi"],
                "politika_birim_adi": policy["politika_birim_adi"],
                "denetim_durumu": "dogrulandi_edu_tr",
            }

    combined = list(rows_by_domain.values()) + extra_rows
    rank = {"S4": 0, "S3": 1, "S2": 2, "S1": 3, "taranmadi": 4}
    combined.sort(
        key=lambda r: (
            rank.get(r["politika_duzeyi"], 5),
            -r["atif_sayisi"],
            r["kurum_adi"],
        )
    )
    return combined


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="akademik-ayna sıfır bağımlılıklı açık veri çekici (OpenAlex + Europe PMC)."
    )
    parser.add_argument(
        "--target",
        choices=("all", "openalex_works", "openalex_trends", "europepmc", "institutions"),
        default="all",
        help="Çekilecek veri seti hedefi (varsayılan: all).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Dosya yazmadan çekim sonuçlarını ve satır sayılarını raporlar.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=25,
        help="HTTP istek zaman aşımı (saniye).",
    )
    args = parser.parse_args()

    summary: dict[str, Any] = {
        "cekim_tarihi": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "cekim_zamani_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "arac": "veri-setleri/acik_veri_cekici.py",
        "surum": "5.0.0",
        "lisans": "CC BY-SA 4.0 (üstveri kaynakları CC0 / açık erişim)",
        "kaynak_apiler": [
            "OpenAlex REST API (api.openalex.org)",
            "Europe PMC REST API (ebi.ac.uk/europepmc)",
        ],
        "veri_setleri": {},
    }

    if args.target in ("all", "openalex_works"):
        print("[CEKILIYOR] OpenAlex akademik mobbing makaleleri...")
        oa_rows = fetch_openalex_works(timeout=args.timeout)
        print(f"  -> {len(oa_rows)} filtrelenmis ve tekillestirilmis kayit")
        if not args.dry_run:
            write_csv(
                OPENALEX_WORKS_CSV,
                [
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
                ],
                oa_rows,
            )
        summary["veri_setleri"][OPENALEX_WORKS_CSV.name] = {
            "satir_sayisi": len(oa_rows),
            "kaynak": "OpenAlex Works API",
            "filtre": "ilgililik + biyolojik mobbing dislama + DOI/ID tekillestirme",
        }

    if args.target in ("all", "openalex_trends"):
        print("[CEKILIYOR] OpenAlex 2000-2026 yillik trend serisi...")
        trend_rows = fetch_openalex_trends(timeout=args.timeout)
        print(f"  -> {len(trend_rows)} yillik satir (2000-2026)")
        if not args.dry_run:
            write_csv(
                TREND_CSV,
                [
                    "yil",
                    "kuresel_akademik_mobbing",
                    "turkiye_mobbing_genel",
                    "turkiye_akademik_mobbing",
                    "tip_egitimi_zorbalik",
                ],
                trend_rows,
            )
        summary["veri_setleri"][TREND_CSV.name] = {
            "satir_sayisi": len(trend_rows),
            "kaynak": "OpenAlex Group-By API (publication_year)",
            "aralik": "2000-2026",
        }

    if args.target in ("all", "europepmc"):
        print("[CEKILIYOR] Europe PMC / PubMed akademik & tip mobbing kayitlari...")
        epmc_rows = fetch_europepmc(timeout=args.timeout)
        print(f"  -> {len(epmc_rows)} filtrelenmis ve tekillestirilmis kayit")
        if not args.dry_run:
            write_csv(
                EUROPEPMC_CSV,
                [
                    "pmid",
                    "pmcid",
                    "doi",
                    "yil",
                    "baslik",
                    "dergi",
                    "acik_erisim",
                    "atif_sayisi",
                    "kapsam",
                ],
                epmc_rows,
            )
        summary["veri_setleri"][EUROPEPMC_CSV.name] = {
            "satir_sayisi": len(epmc_rows),
            "kaynak": "Europe PMC REST API (PubMed/PMC)",
            "filtre": "ilgililik + biyolojik mobbing dislama + PMID/DOI tekillestirme",
        }

    if args.target in ("all", "institutions"):
        print("[CEKILIYOR] OpenAlex Turkiye yuksekogretim kurumlari (ROR envanteri)...")
        inst_rows = fetch_turkish_institutions(timeout=args.timeout)
        audited = sum(1 for r in inst_rows if r["denetim_durumu"] == "dogrulandi_edu_tr")
        print(f"  -> {len(inst_rows)} kurum ({audited} dogrulanmis .edu.tr politika profili)")
        if not args.dry_run:
            write_csv(
                INSTITUTIONS_CSV,
                [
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
                ],
                inst_rows,
            )
        summary["veri_setleri"][INSTITUTIONS_CSV.name] = {
            "satir_sayisi": len(inst_rows),
            "politika_dogrulanan_kurum": audited,
            "kaynak": "OpenAlex Institutions API + dogrulanmis .edu.tr politika matrisi",
        }

    if not args.dry_run and args.target == "all":
        SUMMARY_JSON.write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"[YAZILDI] {SUMMARY_JSON.name}")

    print("-" * 55)
    print("Islem tamamlandi." + (" (dry-run: dosya yazilmadi)" if args.dry_run else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
