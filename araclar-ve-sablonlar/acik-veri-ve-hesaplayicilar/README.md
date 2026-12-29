# Açık Veri Şemaları ve İklim Anketi Hesaplayıcısı

![Açık veri ve k-anonimlik illüstrasyonu](../../gorseller/acik-veri-ve-k-anonimlik.jpg)

Bu dizin, [Anonim Kampüs İklim Anketi](../kampus-iklim-anketi.md) ile [Bağımsız Kampüs Ombudsmanlığı Tasarım Modeli](../../cozum-tasarimlari/ombudsmanlik-modeli.md) belgelerini doğrudan çalıştırılabilir veri şemalarına, **tamamen kurgusal/anonim örnek dosyalara** ve sıfır bağımlılıklı bir analiz CLI aracına dönüştürür.

> **Önemli Gizlilik Notu:** Bu dizindeki tüm CSV ve JSON örnekleri eğitim, test ve şema doğrulama amaçlı **kurgusal verilerdir** (`"veri_turu": "kurgusal-ornek"`). Gerçek kişi, birim, e-posta, telefon veya kimlik numarası içermez.

## Dosya İçeriği

| Dosya | Tür | Açıklama |
| :--- | :--- | :--- |
| [seffaflik_raporu_sema.json](./seffaflik_raporu_sema.json) | JSON Schema Draft 2020-12 | Yıllık anonim şeffaflık raporu için doğrulama şeması (`SUPPRESSED_K10`, `SUPPRESSED_SECONDARY` ve `medyan / IQR / P90` SLA metriklerini destekler). |
| [ornek_seffaflik_raporu.json](./ornek_seffaflik_raporu.json) | Örnek JSON | Şemayla %100 uyumlu kurgusal rapor. 2×2 `birim_x_kanal_matrisi` bloğunda birincil + ikincil bastırma ve `ornek_iklim_anketi_ozet.csv` ile birebir tutarlı genel özet yer alır. |
| [ornek_ombudsmanlik_ozet.csv](./ornek_ombudsmanlik_ozet.csv) | Örnek CSV | `OA`, `AA`, `AD`, `ID` eksen bazlı ve `TOPLAM` satırlı kurgusal ombudsmanlık özeti (`n = 128`). |
| [ornek_iklim_anketi_ozet.csv](./ornek_iklim_anketi_ozet.csv) | Örnek CSV | 25 kapalı uçlu madde (`q01`–`q25`, 1–5 Likert) ve 3 kurgusal birim içeren örnek anket verisi (`BIRIM_A`: 14, `BIRIM_B`: 12, `BIRIM_C`: 7 yanıt). |
| [iklim_analiz.py](./iklim_analiz.py) | Python 3.10+ CLI | Sıfır dış bağımlılıklı analiz aracı. k-anonimlik birincil/ikincil bastırma, dağılım ölçüleri, Bottom-2-Box, Cronbach α ve risk sınıflandırması üretir. |
| [dilekce_uretici.py](./dilekce_uretici.py) | Python 3.10+ CLI | %100 yerel, sıfır dış bağımlılıklı dilekçe taslağı üretici. `1`–`14` numaralı tüm şablonları (`--list`, `--sample`, `--json-input`, `--interactive`, `--output`) hukuki uyarı ve EBYS hatırlatmasıyla üretir. |
| [protokol_uretici.py](./protokol_uretici.py) | Python 3.10+ CLI | CRediT (14 rol) + ICMJE 4/4 etik denetimli yazarlık matrisi, AAMC danışman–öğrenci mutabakatı (`0–100` güvenlik skoru) ve Devlet/Vakıf Ombudsmanlık yönerge taslağı üreticisi. |
| [dosya_hazirlik_denetleyici.py](./dosya_hazirlik_denetleyici.py) | Python 3.10+ CLI | Olay günlüğü JSON/CSV dosyalarını başvuru otopsisi ölçütlerine göre denetler (kronoloji, yazılı kanıt, EBYS, İYUK adli tatil kontrollü süreler, `--anonymize-check`, `--export-anonymized` PII maskeleme ve `--ics` takvim üretimi). |
| `docs/dosya-denetleyici.html` | Çevrimdışı Web Arayüzü | `dosya_hazirlik_denetleyici.py` aracının RAM içi tarayıcı karşılığı: canlı olay tablosu, `0–100` SVG hazırlık göstergesi, tek tıkla PII maskeleme ve `.ics` / `.md` / `.json` dışa aktarımı. |
| `seffaflik_raporu_dogrulayici.py` | Python 3.10+ CLI *(tarayıcı dışı)* | `seffaflik_raporu_sema.json` şemasına göre yıllık şeffaflık raporu JSON dosyalarının yapısal uyumunu, toplam tutarlılığını ve `SUPPRESSED_K10` / `SUPPRESSED_SECONDARY` bastırma kurallarını doğrulayan yerel CLI aracı (çıkış kodu `0` = geçerli). |
| `docs/iklim-analiz.html` | Çevrimdışı Web Arayüzü | `iklim_analiz.py` hesaplamalarının sunucuya veri göndermeden tarayıcıda çalışan etkileşimli web karşılığı. |
| `docs/dilekce-araci.html` | Çevrimdışı Web Arayüzü | `dilekce_uretici.py` şablonlarının (`1`–`14`) tarayıcıda %100 yerel çalışan dilekçe taslağı üretme arayüzü. |
| `docs/protokol-studyosu.html` | Çevrimdışı Web Arayüzü | `protokol_uretici.py` aracının tarayıcı karşılığı: CRediT/ICMJE matrisi, danışman mutabakatı ve yönerge uyarlayıcı. |
| `docs/kurum-kiyas.html` | Çevrimdışı Web Arayüzü | 20 soruluk kurumsal olgunluk tanılama, SVG radar grafiği, 29 `.edu.tr` üniversite benchmarkı ve 30/60/90 gün eylem planlayıcı. |

## `iklim_analiz.py` Kullanımı

Araç yalnızca Python 3.10+ standart kütüphanesini kullanır (`pip install` gerekmez) ve Windows terminalinde UTF-8 uyumludur.

### Temel Komutlar

Markdown raporu (varsayılan, `min_k = 10`):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py \
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv
```

JSON çıktısı (otomasyon ve pano entegrasyonu için):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py \
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv \
  --format json
```

Windows PowerShell tek satır örneği:

```powershell
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv --min-k 10 --format markdown
```

Farklı bir asgari eşik ile deneme (ör. simülasyon amaçlı `--min-k 5`; gerçek raporlamada **`n >= 10`** önerilir):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py \
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv \
  --min-k 5 --format markdown
```

### Hesaplanan Boyutlar ve Metrikler

Boyut eşleştirmesi [kampus-iklim-anketi.md](../kampus-iklim-anketi.md) ölçeğiyle birebir aynıdır:

- **`A` (`q01`–`q05`):** Değerlendirme ve Karar Şeffaflığı
- **`B` (`q06`–`q10`):** İletişim Kültürü ve Saygı
- **`C` (`q11`–`q15`):** Görev, Yük ve Emek Adaleti
- **`D` (`q16`–`q20`):** Denetim, Güvenlik ve Başvuru Kanalları
- **`E` (`q21`–`q25`):** Akran İklimi ve Dijital Ortam
- **`GENEL` (`q01`–`q25`):** Genel İklim İndeksi

Her boyut için:

- **Ortalama** ve **Standart Sapma (`SD`)** (örneklem, `ddof=1`)
- **Medyan** ve **IQR (`Q3 - Q1`)** (doğrusal interpolasyonlu / R-7 yöntemi)
- **Bottom-2-Box (`%`):** İlgili boyuttaki tüm madde yanıtları içinde `1` veya `2` seçilme yüzdesi
- **Cronbach Alfa (`α`):** Boyut içi iç tutarlılık katsayısı (varyans `0` veya `n < 2` ise JSON'da `null`, Markdown'da `—`)
- **Risk Düzeyi:**
  - `4.00 – 5.00`: Düşük risk
  - `3.00 – 3.99`: Orta / İzleme
  - `2.00 – 2.99`: Yüksek risk
  - `1.00 – 1.99`: Kritik sistemik sinyal

## `dilekce_uretici.py` Kullanımı

%100 yerel çalışan ve ağ bağlantısı gerektirmeyen dilekçe taslağı üreticisi `1`–`14` numaralı kurumsal başvuru şablonlarını (bkz. [dilekce-iskeletleri.md](../dilekce-iskeletleri.md)) tek bir CLI altında toplar. Üretilen her taslağın üstünde **hukuki sorumluluk reddi** ve **EBYS kayıt numarası hatırlatması** otomatik olarak yer alır.

Tüm şablonları mevzuat ve kritik süre notlarıyla listeleme:

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dilekce_uretici.py --list
```

İzinli yer tutucularla (`[Ad Soyad]`, `ad.soyad@ornek.edu.tr`, `[Üniversite Adı]` vb.) örnek dilekçe üretme:

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dilekce_uretici.py --template 9 --sample
```

Yerel JSON dosyasından doldurma ve UTF-8 dosyaya kaydetme (eksik alanlar varsayılan yer tutucuyla korunur):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dilekce_uretici.py \
  --template 10 --json-input alanlar.json --output taslak.txt
```

Etkileşimli (adım adım terminal) doldurma:

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dilekce_uretici.py --template 11 --interactive
```

## `seffaflik_raporu_dogrulayici.py` Kullanımı

Yıllık anonim şeffaflık raporu JSON dosyalarını Senato onayı ve kamuoyu duyurusu öncesinde [seffaflik_raporu_sema.json](./seffaflik_raporu_sema.json) şemasına, toplam tutarlılığına ve `SUPPRESSED_K10` / `SUPPRESSED_SECONDARY` kurallarına karşı yerel olarak doğrulamak için kullanılır. Süreç bütünlüğü ve onay rubriği için bkz. [Yıllık Şeffaflık Raporu Hazırlama Kılavuzu](../../uygulama-rehberleri/yillik-seffaflik-raporu-hazirlama-kilavuzu.md).

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_dogrulayici.py \
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json
```

Windows PowerShell tek satır örneği:

```powershell
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_dogrulayici.py araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json
```

Yayımlama öncesinde `seffaflik_raporu_dogrulayici.py` ile birlikte PII ve bağlantı taraması yapan [kontroller.py](../dogrulama-araclari/kontroller.py) aracının da **`exit code = 0`** ile tamamlanması beklenir.

## `protokol_uretici.py` Kullanımı

Üç önleyici protokolü (CRediT/ICMJE yazarlık matrisi, AAMC danışman–öğrenci mutabakatı ve Devlet/Vakıf Ombudsmanlık yönergesi) %100 yerel üretir:

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py --list
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py --type credit --sample --check-ethics
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py --type mutabakat --sample --format json
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py --type yonerge --sample
```

## `dosya_hazirlik_denetleyici.py` Kullanımı

Yerel olay günlüğü (`.json` veya `.csv`) dosyasını [basvuru-basari-ve-basarisizlik-otopsisi.md](../../saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md) ölçütlerine göre denetler (`0–100` hazırlık skoru, EBYS/kanıt/kronoloji kontrolü, yasal süre hatırlatmaları ve `--anonymize-check` PII taraması):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dosya_hazirlik_denetleyici.py --sample
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dosya_hazirlik_denetleyici.py --input gunluk.json --anonymize-check --format json
```

## Çevrimdışı Web Karşılıkları (`docs/`)

CLI araçlarını terminal kurmadan, %100 yerel ve ağ bağlantısı gerektirmeden tarayıcıda kullanmak için dört web stüdyosu sunulmaktadır:

- **`docs/iklim-analiz.html`:** `iklim_analiz.py` aracının tarayıcı tabanlı karşılığı (`k >= 10` birincil ve ikincil bastırma, boyut skorları, Bottom-2-Box ve Cronbach α çıktıları).
- **`docs/dilekce-araci.html`:** `dilekce_uretici.py` aracının tarayıcı tabanlı karşılığı (`1`–`14` numaralı dilekçe iskeletlerinin yer tutucularla yerel olarak doldurulması ve dışa aktarılması).
- **`docs/protokol-studyosu.html`:** `protokol_uretici.py` aracının tarayıcı karşılığı (CRediT/ICMJE matrisi + SVG grafik, AAMC mutabakatı ve `32+1` maddelik yönerge uyarlayıcı).
- **`docs/kurum-kiyas.html`:** 20 soruluk kurumsal olgunluk tanılama, canlı SVG radar grafiği, 29 `.edu.tr` benchmark ve 30/60/90 günlük eylem planlayıcısı.

## Güvenlik ve k-Anonimlik İlkeleri

1. **Birincil Bastırma (`SUPPRESSED_K10`):** Yanıt sayısı `n < min_k` (varsayılan `10`) olan birimler ayrı raporlanmaz; tam kişi sayıları ve skorları gizlenir.
2. **İkincil (Tamamlayıcı) Bastırma (`SUPPRESSED_SECONDARY`):**
   - `iklim_analiz.py` içinde tam olarak **1 birim** birincil bastırıldığında, `TUM_BIRIMLER` toplamından fark alınarak gizli birimin geri hesaplanmasını önlemek için **en küçük ikinci birim** otomatik olarak `SUPPRESSED_SECONDARY` ile bastırılır.
   - `ornek_seffaflik_raporu.json` içindeki `birim_x_kanal_matrisi` (2×2 tablo) bloğunda satır ve sütun toplamları açıkken tek bir küçük hücreyi korumak için kalan üç iç hücre de `SUPPRESSED_SECONDARY` olarak maskelenir.
3. **PII Yasağı:** Bu araç veya şemalar gerçek kurumlarda kullanılmadan önce ham CSV dosyalarından ad-soyad, e-posta, telefon, öğrenci/sicil numarası ve tekilleştirici demografik kesişimler kesinlikle çıkarılmalıdır. Depodaki doğrulama kontrolü için bkz. [kontroller.py](../dogrulama-araclari/kontroller.py).

## Lisans

Bu depodaki [çift lisans yapısı](../../LICENSE) uyarınca:

- **`iklim_analiz.py`**, **`dilekce_uretici.py`**, **`protokol_uretici.py`**, **`dosya_hazirlik_denetleyici.py`** ve **`seffaflik_raporu_dogrulayici.py`** kaynak kodları **MIT Lisansı** ile lisanslanmıştır.
- Bu `README.md`, şema açıklamaları ve örnek şablon/veri belgeleri **CC BY-SA 4.0** ile sunulmaktadır.
