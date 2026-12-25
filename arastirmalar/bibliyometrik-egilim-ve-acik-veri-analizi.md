# Bibliyometrik Eğilim, Kurumsal Kapsama Boşluğu ve Açık Veri Analizi (2000–2026)

![Açık veri gözlemevi illüstrasyonu](../gorseller/acik-veri-gozlemevi.svg)

> **Metodoloji ve Şeffaflık Notu:** Bu rapor, `akademik-ayna` deposunun sıfır bağımlılıklı açık veri çekici aracı (`veri-setleri/acik_veri_cekici.py`) ile **23 Aralık 2026** tarihinde **OpenAlex REST API** ve **Europe PMC / PubMed REST API** birincil açık bilim kaynaklarından çekilen veriler ile depodaki doğrulanmış hukuk/ombudsmanlık/resmî istatistik veri setlerinin deterministik sentezidir. Tüm toplu CSV dosyalarında sıfır kişisel veri (PII) ilkesi ve URL hijyeni uygulanmış; biyolojik/hayvan davranışı anlamındaki *"mobbing"* kayıtları sıkı başlık/konu süzgeciyle dışlanmıştır.

> **"Reliability, Honesty, Respect, and Accountability — ayrımcılık, dışlama, güç dengesizlikleri ve toksik araştırma ortamları bilimsel güvenilirliği ve veri bütünlüğünü bizzat zedeler."**
> — *ALLEA, European Code of Conduct for Research Integrity (Revised Edition 2023, DOI: 10.26356/ECOC)*

> **"n = 6.320 doktora öğrencisinin %21'i zorbalık (bullying) bildirmiş (faili bildirenlerde %48 danışman/PI); %36'sı anksiyete veya depresyon için yardım aramıştır."**
> — *Nature Global PhD Survey (2019)* · [Lisansüstü ve Araştırma Görevlisi Raporu](./lisansustu-ve-arastirma-gorevlisi-raporu.md)

---

## 1. Yönetici Özeti ve Açık Veri Mimarisi (`v5.0`)

`akademik-ayna v5.0`, nitel ve hukuki inceleme birikimini **8 makinece okunabilir CSV veri seti** ve toplam **680 yapılandırılmış satırdan** oluşan doğrulanmış bir açık veri gözlemevine dönüştürmüştür. Etkileşimli tarayıcı içi inceleme aracı için bkz. `docs/veri-gozlemevi.html`.

| # | Veri Seti (`veri-setleri/`) | Satır | Kaynak / Yöntem | Temel Kapsam |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [akademik_literatur_openalex.csv](../veri-setleri/akademik_literatur_openalex.csv) | **191** | OpenAlex Works API (canlı) | `140` küresel, `31` Türkiye yükseköğretim, `20` tıp/sağlık asistanlığı (`%80,6` açık erişim) |
| 2 | [literatur_yillik_trend_openalex.csv](../veri-setleri/literatur_yillik_trend_openalex.csv) | **27** | OpenAlex Group-By API (canlı) | `2000–2026` arası 4 yıllık yayın eğilimi serisi |
| 3 | [pubmed_akademik_mobbing.csv](../veri-setleri/pubmed_akademik_mobbing.csv) | **64** | Europe PMC / PubMed API (canlı) | `31` Türkiye sağlık/akademi, `33` küresel tıp/akademi (`36` açık erişim) |
| 4 | [turkiye_universiteleri_acik_envanter.csv](../veri-setleri/turkiye_universiteleri_acik_envanter.csv) | **242** | OpenAlex Institutions (ROR) + `.edu.tr` | `29` politika denetimli kurum (`1 S4`, `17 S3`, `11 S2`) + `213` envanter kaydı |
| 5 | [yargi_ictihat_veritabani.csv](../veri-setleri/yargi_ictihat_veritabani.csv) | **35** | Yüksek yargı + kurul raporları | `5` AYM, `5` Danıştay/İDDK, `8` Yargıtay, `4` Uyuşmazlık, `5` KDK, `8` TİHEK |
| 6 | [resmi_sikayet_zaman_serisi.csv](../veri-setleri/resmi_sikayet_zaman_serisi.csv) | **47** | Resmî kurum raporları | ALO 170, KDK, TİHEK, CİMER, TBMM, YÖK (`2025–2026`) ve TÜİK beyin göçü |
| 7 | [dogrulanmis_saha_calismalari.csv](../veri-setleri/dogrulanmis_saha_calismalari.csv) | **44** | Literatür ve saha raporları | Resmî istatistik, sendika/TTB anketleri ve hakemli ampirik çalışmalar (`VS-001`–`VS-044`) |
| 8 | [oruntu_frekans_ve_risk_haritasi.csv](../veri-setleri/oruntu_frekans_ve_risk_haritasi.csv) | **30** | Vaka taksonomisi | `OA` (`8`), `AA` (`8`), `AD` (`7`), `ID` (`7`) risk/kök neden/çözüm eşleştirmesi |
| — | **Toplam** | **680** | `veri_ozetleyici.py` ile `0` hata | Tamamı UTF-8, LF satır sonlu, sıfır PII |

---

## 2. 2000–2026 Akademik Mobbing Literatür Eğilimi

OpenAlex `group_by=publication_year` uç noktasından alınan **27 yıllık** zaman serisi, yükseköğretim ve tıp eğitiminde mobbing/zorbalık yayın hacminin 2010 sonrasında üstel biçimde büyüdüğünü göstermektedir:

| Yıl | Küresel Akademik Mobbing | Türkiye Genel Mobbing | Türkiye Akademik Mobbing | Tıp Eğitimi / Asistan Zorbalığı |
| :---: | :---: | :---: | :---: | :---: |
| **2000** | 0 | 4 | 4 | 4 |
| **2005** | 11 | 15 | 11 | 9 |
| **2010** | 7 | 92 | 67 | 13 |
| **2015** | 35 | 325 | 242 | 67 |
| **2018** | 55 | 506 | 423 | 146 |
| **2020** | 66 | 776 | 612 | 210 |
| **2022** | **107** *(zirve)* | 1.084 | 907 | 271 |
| **2023** | 89 | 1.239 | 1.013 | 335 |
| **2024** | 94 | 1.431 | 1.193 | 409 |
| **2025** | 99 | **1.537** *(zirve)* | **1.218** *(zirve)* | 471 |
| **2026*** | 90 | 1.154 | 910 | **488** *(zirve)* |
| **2000–2026 Toplam** | **1.001** | **11.603** | **9.342** | **3.235** |

*\*Not: 2026 yılı indeksleme süreci devam ettiğinden yıl sonu toplamları artış gösterebilir. "Türkiye Genel" ve "Türkiye Akademik" serileri, OpenAlex arama dizininde `authorships.institutions.country_code:TR` filtresiyle eşleşen tüm yayınları yansıtır; dolayısıyla tekil derleme veya ikincil atıf içeren çalışmalar da hacme dahildir.*

**Üç Temel Eğilim Bulgusu:**
1. **2015 → 2025 Sıçraması:** Türkiye kaynaklı akademik mobbing sorgusunda yıllık yayın hacmi **242'den 1.218'e (~5 kat)** yükselmiştir.
2. **Tıp Eğitiminde Kesintisiz Yükseliş:** Tıp eğitimi/asistanlık zorbalığı literatürü **2015'te 67** yayından **2026'da 488** yayına (~7,3 kat) ulaşarak dört seri içinde kesintisiz zirve üreten tek eksen olmuştur.
3. **Nicelik–Müdahale Açığı:** Yayın sayısındaki artışa rağmen, boylamsal kurumsal müdahale ve bağımsız ombudsmanlık etki değerlendirme çalışmaları literatürün küçük bir kesimini oluşturmaya devam etmektedir (bkz. [Rapor #1](./turkiye-akademik-literatur-taramasi.md)).

---

## 3. OpenAlex Literatür Dağılımı ve Yüksek Atıflı Referanslar

Çekilen **191** tekilleştirilmiş OpenAlex kaydının dağılımı:
- **Kategori:** `140` küresel karşılaştırma (`%73,3`), `31` Türkiye yükseköğretim (`%16,2`), `20` tıp/sağlık asistanlığı (`%10,5`).
- **Açık Erişim (OA):** **154** açık erişimli çalışma (**`%80,6`**).
- **Dil Dağılımı:** `168` İngilizce (`en`), `19` Türkçe (`tr`), `2` İspanyolca (`es`), `1` Endonezce (`id`), `1` Fransızca (`fr`).

**En Çok Atıf Alan 5 Kayıt (OpenAlex Doğrudan Sıralaması):**

| Yıl | Atıf | Kategori | Başlık | DOI |
| :---: | :---: | :--- | :--- | :--- |
| 2019 | **1.005** | `tip_saglik_asistan` | *Discrimination, Abuse, Harassment, and Burnout in Surgical Residency Training* | `10.1056/nejmsa1903759` |
| 2020 | **729** | `tip_saglik_asistan` | *Sexual harassment in higher education – a systematic review* | `10.1080/21568235.2020.1729833` |
| 2014 | **616** | `tip_saglik_asistan` | *Survey of Academic Field Experiences (SAFE): Trainees Report Harassment and Assault* | `10.1371/journal.pone.0102172` |
| 2010 | **477** | `kuresel_karsilastirma` | *Faculty Experiences with Bullying in Higher Education: Causes, Consequences, and Management* | `10.2753/atp1084-1806320103` |
| 2009 | **363** | `turkiye_yuksekogretim` | *Bullying among nurses and its effects* | `10.1111/j.1466-7657.2009.00745.x` |

---

## 4. Biyomedikal ve Sağlık Bilimleri Bulguları (Europe PMC / PubMed)

Europe PMC REST API üzerinden çekilen ve sıkı ilgililik süzgecinden geçirilen **64** biyomedikal/sağlık makalesi (`31` Türkiye sağlık/akademi, `33` küresel tıp/akademi; **`36` açık erişim**), hastane-üniversite kesişimindeki kritik riske dikkat çekmektedir. En yüksek atıflı seçki:

- *Effectiveness of school-based programs to reduce bullying perpetration and victimization* (`2021`, `175` atıf)
- *Workplace Bullying and Mental Health: A Meta-Analysis on Cross-Sectional and Longitudinal Data* (`2015`, `166` atıf)
- *Bullying among nurses and its effects* (`2009`, `115` atıf)
- *Workplace bullying in the nursing profession: A cross-cultural scoping review* (`2020`, `90` atıf)
- *Workplace incivility, lateral violence and bullying among nurses* (`2018`, `90` atıf)

Bu dağılım, depodaki [Staj, Klinik ve Saha Uygulamaları Raporu (#15)](./staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md) ve [Tıp/Sağlık Asistanı Hızlı Kartı (`kart-11`)](../hizli-basvuru-kartlari/kart-11-tip-ve-saglik-asistani.md) çıktılarıyla doğrudan örtüşmektedir.

---

## 5. Türkiye Yükseköğretim Ölçeği ve Politika Kapsama Boşluğu

YÖK **2025–2026 Yükseköğretim İstatistikleri Bülteni** ile OpenAlex/ROR envanteri birlikte okunduğunda kurumsal ölçek ve politika boşluğu netleşmektedir:

- **Sistem Ölçeği (YÖK 2025–2026):** **208** yükseköğretim kurumu (`128–129` devlet üniversitesi, `75` vakıf üniversitesi, `4` vakıf MYO), **189.868** öğretim elemanı ve açık öğretim hariç **6.301.434** öğrenci (**330.464** yüksek lisans, **89.665** doktora).
- **ROR Envanter Eşleştirmesi:** OpenAlex Institutions API üzerinden **242** Türkiye eğitim/yükseköğretim kaydı alınmış; bunların içinden kamuya açık `.edu.tr` politika taramasıyla **29 üniversite** doğrulanmıştır ([Rapor #4](./turkiye-universite-politika-ve-birimleri.md)):
  - **`S4` (Bütüncül destek ekosistemi):** `1` kurum (vakıf)
  - **`S3` (Müstakil mobbing kurulu/birimi):** `17` kurum (`15` devlet, `2` vakıf)
  - **`S2` (Komşu birim / İSG / İK dolaylı çerçeve):** `11` kurum (`7` devlet, `4` vakıf)
  - **`taranmadi` (Envanterde açık kayıt taraması bekleyen):** `213` kurum
- **Yayın Hacmi Liderleri (`turkiye_universiteleri_acik_envanter.csv`):** Hacettepe Üni. (`93.681` yayın, `S2`), ODTÜ (`86.365`, `S2`), Ankara Üni. (`82.508`, `S3`), İstanbul Üni. (`82.492`, `S3`) ve İTÜ (`76.617`, `S3`).

```mermaid
flowchart LR
    A["OpenAlex + Europe PMC API"] --> B["acik_veri_cekici.py\n(PII + biyolojik gurultu filtresi)"]
    C["Yargi / KDK / TIHEK / YOK\nve .edu.tr politika taramasi"] --> D["8 CSV Veri Seti\n(680 satir, 0 PII)"]
    B --> D
    D --> E["veri_ozetleyici.py\n(sema + referans + --json)"]
    D --> F["site_senkronize.py\n(data.js + gozlemevi-verisi.js)"]
    F --> G["docs/veri-gozlemevi.html\n(%100 cevrimdisi gozlemevi)"]
```

---

## 6. Yüksek Yargı, KDK ve TİHEK İçtihat Veri Seti Özeti

Yapılandırılan **35 doğrulanmış karar/dosya** (`veri-setleri/yargi_ictihat_veritabani.csv`):
- **Merci dağılımı:** Yargıtay (`8`), TİHEK (`8`), AYM (`5`), Danıştay/İDDK (`5`), KDK (`5`), Uyuşmazlık Mahkemesi (`4`).
- **Sonuç dağılımı:** `14` ihlal/kabul/tavsiye, `9` ret/kabul edilemezlik, `6` inceleme dosyası (tam metin bekleyen TİHEK yükseköğretim dosyaları), `4` görev/usul kararı (tamamı vakıf üni. akademik personel → **idari yargı**), `2` kısmen tavsiye/kısmen kabul.

---

## 7. Yeniden Üretilebilirlik ve Açık Bilim Protokolü

Depodaki tüm veri setleri tek komutla yeniden üretilebilir ve doğrulanabilir:

```bash
# Canli API verilerini yeniden cekmek icin (ag erisimi gerekir)
python veri-setleri/acik_veri_cekici.py --target all

# 8 CSV veri setinin sema, benzersizlik, sayi/yil ve referans dogrulamasi (agsiz)
python veri-setleri/veri_ozetleyici.py
python veri-setleri/veri_ozetleyici.py --json
```

*Sınırlılıklar:* OpenAlex ve Europe PMC dizinleri bazı Türkçe dergilerin (özellikle DergiPark içindeki eski sayılar ve YÖK Ulusal Tez Merkezi) tam metin veya atıf kayıtlarını eksik kapsayabilir; bu nedenle ulusal nitel/tez literatürü için [Rapor #1](./turkiye-akademik-literatur-taramasi.md) ile birlikte okunmalıdır.
