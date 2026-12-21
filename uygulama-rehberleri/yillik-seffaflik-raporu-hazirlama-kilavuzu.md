# Yıllık Anonim Şeffaflık Raporu Hazırlama Kılavuzu (SOP)

![Yıllık şeffaflık ve saha verisi illüstrasyonu](../gorseller/yillik-seffaflik-ve-saha-verisi.jpg)

> [!NOTE]
> **Kapsam ve Hedef Kitle:** Bu uygulama kiti; **üniversite ombudsmanlık ofisleri**, **eşitlik / psikolojik tacizle mücadele birimleri** ve **kurumsal kalite komisyonları** için **6 aşamalı, tekrarlanabilir ve PII'sız yıllık şeffaflık raporu hazırlama prosedürüdür (SOP)**. Tüm sayısal ve kurumsal örnekler eğitim amaçlı kurgusal yer tutuculardır (`KURUM_ORNEK_01`, `ad.soyad@ornek.edu.tr`); gerçek kişisel veri (PII) içermez ve bağlayıcı hukuki mütalaa yerine geçmez.

İlgili teknik ve yönetişim kaynakları: [Ölçüm Metodolojisi ve Açık Veri Standardı](../arastirmalar/olcum-metodolojisi-ve-acik-veri-standardi.md) · [Anonim Kampüs İklim Anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md) · [Ombudsmanlık Tasarım Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) · [Açık Veri Şemaları ve Hesaplayıcılar](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md) · [Senato Sunum ve İkna Paketi](./senato-sunum-ve-ikna-paketi.md)

---

## Yayın Süreci Özeti

```mermaid
flowchart LR
    A["1. Veri Toplama ve Birim Kodlama (PII Arındırma)"] --> B["2. İklim Analizi ve Bastırma (k >= 10, ikincil)"]
    B --> C["3. JSON Rapor Üretimi (seffaflik_raporu_sema.json)"]
    C --> D["4. Otomatik Doğrulama (Çıkış Kodu = 0)"]
    D --> E["5. Senato Sunumu, Onay Rubriği ve RACI"]
    E --> F["6. Kamuoyu Şeffaflık Duyurusu ve Arşiv"]
```

---

## Aşama 1: Veri Toplama ve Birim Kodlama

Yıllık raporlamada en sık gizlilik hatası, analiz sırasında değil **ham veri toplama aşamasında** yapılır. Rapor dönemi kapanmadan önce aşağıdaki veri hijyeni kuralları uygulanır:

1. **PII sıfır ilkesi:** Ham başvuru ve anket tablolarında ad-soyad, öğrenci/sicil numarası, TCKN, telefon, e-posta, IP adresi, cihaz kimliği veya serbest metin içinde kişiyi işaret eden olay ayrıntıları tutulmaz.
2. **Kapalı listeler ve anonim birim kodları:** Bölüm, fakülte ve enstitü adları yerine sabit anonim kodlar (`BIRIM_A`, `BIRIM_B`, `BIRIM_GRUP_A` vb.) kullanılır; serbest metin sütunları yayımlanan açık JSON/CSV paketine aktarılmaz.
3. **`k >= 10` asgari katılımcı planlaması:** Küçük anabilim dalları veya az sayıda personel/öğrenci içeren alt birimler, tekil kişi eşleştirme riskini azaltmak üzere **toplama aşamasında** üst birim gruplarına (`BIRIM_GRUP_*`) bağlanır.
4. **Kayıt şeması bütünlüğü:** İklim anketi CSV çıktısında yalnızca kapalı uçlu 25 madde (`q01`–`q25`, 1–5 Likert tam sayı) ile `birim_kodu` tutulur (örnek yapı: [ornek_iklim_anketi_ozet.csv](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv)). Ombudsmanlık özeti ise `OA`, `AA`, `AD`, `ID` eksen kodlarıyla özetlenir ([ornek_ombudsmanlik_ozet.csv](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_ombudsmanlik_ozet.csv)).

**Aşama 1 çıkış kontrolü:**

- [ ] Tüm tarihler ISO 8601 (`YYYY-AA-GG`) biçiminde ve rapor dönemiyle uyumlu mu?
- [ ] Başvuru kapanış durumları kapalı kategoriye (`onleyici_kanal_cozulen`, `resmi_kurula_yonlendirilen`, `acik_dosya`, `kapsam_disi_kapanan`) ayrıldı mı?
- [ ] Ham CSV içinde hiçbir serbest metin şikâyet özeti veya tanımlayıcı demografik kesişim kalmadı mı?

---

## Aşama 2: İklim Anketi Analizi ve Bastırma (`k >= 10` + İkincil Bastırma)

Anonimleştirilmiş CSV dosyası iki **tamamen yerel / çevrimdışı** araçtan biriyle işlenir:

- **CLI aracı:** [iklim_analiz.py](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py) *(sıfır dış bağımlılık, Python 3.10+)*
- **Tarayıcı (çevrimdışı) karşılığı:** `docs/iklim-analiz.html` *(sunucuya veri göndermeden yerel CSV işleme arayüzü; yayımlanmadan önce ağ trafiği kapalı ortamda çalıştırılabilir)*

```powershell
# Markdown özet raporu (varsayılan min_k = 10)
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py `
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv

# Makinece okunabilir JSON çıktısı (Aşama 3 aktarımı için)
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py `
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv `
  --min-k 10 --format json
```

### Bastırma Kuralları

| Bastırma Kodu | Tetiklenme Koşulu | Amaç |
| :--- | :--- | :--- |
| **`SUPPRESSED_K10`** *(Birincil)* | Bir birim veya çapraz hücrede gözlem/katılımcı sayısı `n < 10` olduğunda | Küçük grupta tekil katılımcının veya başvuranın tahmin edilmesini önlemek. |
| **`SUPPRESSED_SECONDARY`** *(İkincil / Tamamlayıcı)* | Satır, sütun veya `TUM_BIRIMLER` toplamı açıkken gizli bir hücre çıkarma işlemiyle geri hesaplanabildiğinde | Matematiksel fark alma (*differencing*) yoluyla birincil bastırmanın aşılmasını engellemek. |

### `2×2` Çapraz Tablo Sızıntı Örneği

[ornek_seffaflik_raporu.json](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json) dosyasındaki `birim_x_kanal_matrisi` bloğu, en sık yapılan ikincil sızıntıyı somut olarak gösterir:

| Birim Grubu | Önleyici Kanal | Resmî Yönlendirme | Satır Toplamı |
| :--- | :---: | :---: | :---: |
| `BIRIM_GRUP_A` | `SUPPRESSED_SECONDARY` | `SUPPRESSED_SECONDARY` | `38` |
| `BIRIM_GRUP_B` | `SUPPRESSED_SECONDARY` | **`SUPPRESSED_K10`** | `22` |
| **Sütun Toplamı** | `37` | `23` | **`60`** |

**Neden kalan üç iç hücre de gizlenir?** Satır (`38`, `22`) ve sütun (`37`, `23`) toplamları açıkken herhangi **tek bir iç hücrenin** bile yayımlanması, kalan üç hücrenin — dolayısıyla `SUPPRESSED_K10` ile korunan `BIRIM_GRUP_B / resmi_yonlendirme` değerinin — kesin olarak hesaplanmasına yol açar. Aynı ilke `iklim_analiz.py` içinde de uygulanır: tam olarak **1 birim** birincil bastırıldığında, `TUM_BIRIMLER` toplamından geri hesaplamayı engellemek için en küçük ikinci birim otomatik olarak `SUPPRESSED_SECONDARY` ile maskelenir.

---

## Aşama 3: Makinece Okunabilir JSON Üretimi (`seffaflik_raporu_sema.json`)

Kurumsal şeffaflık raporu yalnızca PDF duyuru olarak değil, denetlenebilir ve yıllar arası kıyaslanabilir JSON olarak da üretilir. Zorunlu **14 kök alanın** tamamı [seffaflik_raporu_sema.json](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_sema.json) (`Draft 2020-12`, sürüm `1.0.0`) şemasına uymalıdır:

| Kök Alan | Tür / Kısıt | Açıklama ve Örnek Kaynak |
| :--- | :--- | :--- |
| `sema_surumu` | Sabit `"1.0.0"` | Şema anlamsal sürümü. |
| `rapor_id` | Desen `^[A-Z0-9_-]{4,64}$` | Boşluksuz anonim rapor kimliği (ör. `ORNEK_RAPOR_2025_2026`). |
| `veri_turu` | Enum | Eğitim/test için `"kurgusal-ornek"`, gerçek kurum raporu için `"anonimlestirilmis-kurumsal"`. |
| `kurum_kodu` | Desen `^[A-Z0-9_-]{3,40}$` | Anonim kurum kodu (ör. `KURUM_ORNEK_01`). |
| `rapor_donemi` | Nesne | `akademik_yil` (`YYYY-YYYY`), `baslangic_tarihi`, `bitis_tarihi`, `yayim_tarihi`. |
| `gizlilik_politikasi` | Nesne | `asgari_esik_k` (`>= 10`), `birincil_bastirma_kodu` (`SUPPRESSED_K10`), `ikincil_bastirma_kodu` (`SUPPRESSED_SECONDARY`), `ikincil_bastirma_uygulandi`, `aciklama`. |
| `basvuru_ozeti` | Nesne (bastırılabilir sayı) | `toplam_basvuru`, `onleyici_kanal_cozulen`, `resmi_kurula_yonlendirilen`, `acik_dosya`, `kapsam_disi_kapanan`. |
| `eksen_dagilimi` | Dizi (tam 4 öğe) | `OA`, `AA`, `AD`, `ID` eksenlerinin her biri için başvuru ve kapanış kırılımı. |
| `birim_x_kanal_matrisi` | Nesne | Birim grubu × kanal çapraz tablosu (`sutun_toplamlari`, `genel_toplam`, `satirlar`); en az 2 satır. |
| `sla_metrikleri` | Nesne | Çarpık dağılımları doğru yansıtan üç süreç süresi (`ilk_alindi_bildirimi_is_gunu`, `on_degerlendirme_is_gunu`, `arabuluculuk_kapanis_is_gunu`). |
| `misilleme_ve_guvenlik` | Nesne | `izleme_60_gun_tamamlanan`, `izleme_180_gun_tamamlanan`, `misilleme_bildirimi_sayisi`, `gizlilik_ihlali_sayisi`. |
| `iklim_anketi_ozeti` | Nesne | `anket_donemi`, `katilimci_sayisi`, bastırılan birim sayıları, `genel_indeks_ortalama`, `guven_maddesi_q17_ortalama` ve 5 boyut (`A`–`E`). |
| `yapisal_kok_nedenler` | Dizi (min 1) | `kod` (`R1`, `R3` vb.), `iliskili_eksenler`, `baslik`, `gozlem_ozeti`. |
| `duzeltici_aksiyonlar` | Dizi (min 1) | `aksiyon_kodu`, `sorumlu_rol`, `hedef_donem` (`YYYY-Q1..Q4`), `durum`, `ozet`. |

### Medyan / IQR / P90 Tabanlı SLA Raporlaması

Başvuru çözüm süreleri çoğunlukla sağa çarpıktır (tek bir karmaşık dosya ortalamayı yukarı çekebilir). Bu nedenle `sla_metrikleri` altındaki her `sure_dagilimi` nesnesinde ortalama tek başına kullanılmaz; aşağıdakiler birlikte raporlanır:

- **`hedef_is_gunu`:** Kurumun önceden ilan ettiği SLA hedefi (bkz. [Kriz ve Başvuru Akışı Protokolü](./kriz-ve-basvuru-akisi-protokolu.md)).
- **`orneklem_sayisi`:** İlgili aşamayı tamamlayan dosya sayısı (`n < 10` ise bastırılır).
- **`medyan`:** Dosyaların yarısının tamamlandığı tipik iş günü süresi.
- **`iqr` (`Q3 - Q1`):** Sürelerin ortadaki %50'lik yayılımı (istikrar göstergesi).
- **`p90`:** Dosyaların %90'ının tamamlandığı üst sınır süresi (tıkanma erken uyarı göstergesi).
- **`ortalama`:** Yalnızca tamamlayıcı/kıyaslama bilgisi olarak.

*(Referans dosya: [ornek_seffaflik_raporu.json](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json).)*

---

## Aşama 4: Otomatik Doğrulama (Çıkış Kodu `0` Şartı)

Yayımlama veya Senato gündemine alma öncesinde rapor JSON'u ve eşlik eden Markdown özetleri iki yerel doğrulayıcıdan geçirilir. Her iki komutun da **sıfır hata (`exit code = 0`)** vermesi zorunludur:

1. **Şema, toplam tutarlılığı ve ikincil bastırma doğrulaması:** `seffaflik_raporu_dogrulayici.py` CLI aracı.
2. **PII, dosya adı, JSON sözdizimi ve bağlantı doğrulaması:** [kontroller.py](../araclar-ve-sablonlar/dogrulama-araclari/kontroller.py).

```powershell
# 1. Şeffaflık raporu şema + k-anonimlik + bastırma doğrulaması
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_dogrulayici.py `
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json
$exit1 = $LASTEXITCODE

# 2. Genel PII, JSON ve bağlantı doğrulaması
python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py
$exit2 = $LASTEXITCODE

Write-Output "seffaflik_raporu_dogrulayici exit=$exit1 | kontroller exit=$exit2"
```

> [!IMPORTANT]
> **Yayın Kapısı (*Release Gate*):** Yukarıdaki komutlardan herhangi biri `0` dışında bir çıkış kodu üretirse rapor **yayımlanmaz**. Hata çıktısındaki ilgili alan (`SUPPRESSED_SECONDARY` eksikliği, toplam uyuşmazlığı, şemada tanımsız alan veya olası PII eşleşmesi) kaynak veride düzeltildikten sonra doğrulama baştan çalıştırılır.

---

## Aşama 5: Senato Sunum, Onay Rubriği ve RACI Tablosu

Doğrulanan anonim rapor, yönetici özeti ve düzeltici aksiyon tablosu ile birlikte Senato / Mütevelli Heyeti gündemine sunulur (sunum iskeleti için bkz. [Senato Sunum ve İkna Paketi](./senato-sunum-ve-ikna-paketi.md)).

### 5.1. RACI Sorumluluk Matrisi

*(Kodlar: **`R`** = Uygulayan / *Responsible*, **`A`** = Nihai Onaylayan / *Accountable*, **`C`** = Görüş Alınan / *Consulted*, **`I`** = Bilgilendirilen / *Informed*.)*

| Süreç Adımı | Ombudsmanlık / Eşitlik Birimi | Veri / Kalite Komisyonu | Hukuk & KVKK Sorumlusu | Rektörlük / Senato | Öğrenci & Personel Temsilcileri |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1. PII'sız veri toplama ve birim kodlama | **R** | **C** | **C** | **I** | **I** |
| 2. İklim anketi analizi ve `k >= 10` bastırma | **C** | **R** | **C** | **I** | **I** |
| 3. JSON üretimi ve SLA (`medyan/IQR/P90`) derleme | **R** | **C** | **I** | **I** | **I** |
| 4. Otomatik doğrulama (`exit code = 0`) | **R** | **R** | **C** | **I** | **I** |
| 5. Senato sunumu ve aksiyon planı onayı | **R** | **C** | **C** | **A** | **C** |
| 6. Kamuoyu duyurusu ve yıllık açık arşiv | **R** | **I** | **I** | **A** | **I** |

### 5.2. Senato Onay Rubriği

| Değerlendirme Ölçütü | Yetersiz (İade Edilir) | Koşullu (Revizyon Gerekli) | Yayına Uygun (Onaylanır) |
| :--- | :--- | :--- | :--- |
| **Gizlilik ve `k >= 10` uyumu** | `n < 10` hücre açık veya PII/serbest metin sızıntısı var. | Birincil bastırma yapılmış ancak ikincil bastırma açıklanmamış. | `SUPPRESSED_K10` ve `SUPPRESSED_SECONDARY` eksiksiz; otomatik doğrulama `0`. |
| **SLA şeffaflığı** | Yalnızca ortalama süre veya nitel beyan sunulmuş. | `medyan` var, `IQR`/`P90` veya `hedef_is_gunu` eksik. | Üç aşama için `medyan / IQR / P90` ve hedef karşılaştırması tam. |
| **Misilleme ve güvenlik izlemi** | `60.` ve `180.` gün izlem bilgisi hiç yok. | İzlem sayıları var, gizlilik ihlali / bastırma notu belirsiz. | Tamamlanan 60/180 gün izlemeleri ve bastırma politikası açıkça raporlanmış. |
| **Düzeltici aksiyon bağlantısı** | Yalnızca durum tespiti var; sorumlu veya tarih yok. | Genel temenni listesi var, sorumlu rol veya çeyrek hedefi eksik. | Her aksiyonun `aksiyon_kodu`, `sorumlu_rol`, `hedef_donem` ve `durum` alanı tanımlı. |
| **Açık veri erişilebilirliği** | Yalnızca taranmış/aranamaz PDF. | PDF + özet tablo var, JSON şeması uyumsuz. | Erişilebilir özet + `seffaflik_raporu_sema.json` uyumlu makinece okunabilir JSON. |

---

## Aşama 6: Kamuoyu Şeffaflık Duyurusu Şablonu

```text
KONU: [Üniversite Adı] — [YYYY-YYYY] Akademik Yılı Anonim Kampüs İklimi ve
      Ombudsmanlık Şeffaflık Raporu

Tarih: [GG.AA.YYYY]
Rapor Kodu: [RAPOR_ID]  |  Veri Türü: [anonimlestirilmis-kurumsal]
Asgari Hücre Eşiği: k >= 10 (SUPPRESSED_K10 / SUPPRESSED_SECONDARY)

[Üniversite Adı] bünyesinde yürütülen önleyici başvuru, arabuluculuk ve
kampüs iklimi izleme çalışmalarının [YYYY-YYYY] dönemine ait anonimleştirilmiş
yıllık şeffaflık raporu Senato / Mütevelli Heyeti bilgilendirmesi sonrasında
kamuoyunun erişimine açılmıştır.

Öne Çıkan Anonim Bulgular:
- Toplam başvuru (genel): [Sayı / SUPPRESSED_K10]
- Önleyici kanalda çözülen / resmî kurula yönlendirilen: [Sayı] / [Sayı]
- Ön değerlendirme süresi: Medyan [X] iş günü | IQR [Y] | P90 [Z] (hedef: [H])
- Anonim iklim anketi katılımcı sayısı: [n] (bastırılan birim sayısı: [m])
- Genel iklim indeksi / Boyut D (başvuru kanalları güveni): [skor] / [skor]

Gizlilik Güvencesi:
Bu raporda hiçbir kişi adı, e-posta, telefon, kimlik numarası veya tekilleştirici
vaka ayrıntısı yer almaz. 10'un altındaki birimler ve hücreler birincil
(SUPPRESSED_K10), toplamdan geri hesaplanabilen eş hücreler ise ikincil
(SUPPRESSED_SECONDARY) olarak bastırılmıştır.

Öncelikli Yapısal Aksiyonlar ([YYYY-Q#] dönemi):
1. [AKS_01]: [Kısa yapısal iyileştirme özeti — sorumlu rol]
2. [AKS_02]: [Kısa yapısal iyileştirme özeti — sorumlu rol]

Makinece Okunabilir Dosya ve İletişim:
- Şeffaflık Raporu (JSON): [Kurumsal açık arşiv bağlantısı]
- Yöntem ve Başvuru Bilgisi: [Ombudsmanlık Birimi] · ad.soyad@ornek.edu.tr
```

### Arşivleme ve Süreklilik Notu

- Yayımlanan anonim JSON ve duyuru metni kurumsal açık arşivde (ör. kurumsal DSpace/web arşivi) **sabit sürüm ve yıl koduyla** saklanır.
- Bir önceki yılın düzeltici aksiyonlarının kapanış durumu (`planlandi` → `devam_ediyor` → `tamamlandi` / `izlemede`) bir sonraki raporun `duzeltici_aksiyonlar` dizisine taşınarak çok yıllı hesap verebilirlik zinciri kurulur.
- Dışarıya açık hiçbir klasöre ham anket CSV'si, serbest metin yanıtları veya başvuru dilekçesi taraması yüklenmez.
