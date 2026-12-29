# Değişiklik Günlüğü (Changelog)

Bu dosya, `akademik-ayna` deposundaki sürümlerin [Keep a Changelog](https://keepachangelog.com/tr/1.1.0/) düzeninde özet tarihçesini sunar. Proje [Anlamsal Sürümleme](https://semver.org/lang/tr/) yaklaşımını takip eder.

> **Not:** `0.1.0`–`0.3.0` fazları depo kurulumunda tek başlangıç commit'i altında birlikte oluşturulmuş; `0.4.0`, `1.0.0`, `1.1.0`, `2.0.0`, `3.0.0`, `4.0.0`, `4.1.0`, `5.0.0` ve `6.0.0` sürümleri sonraki genişleme commit'lerinde yayınlanmıştır.

## [6.2.0] - 2026-12-29

### Eklendi
- **Yeni %100 çevrimdışı web stüdyosu ([`docs/dosya-denetleyici.html`](./docs/dosya-denetleyici.html)):** `dosya_hazirlik_denetleyici.py` aracının tarayıcı belleğinde (RAM) çalışan interaktif karşılığı — `.json`/`.csv` olay günlüğü yükleme veya canlı satır düzenleyici, `0–100` SVG hazırlık göstergesi, 7 ölçütlü puan dağılımı, 8 maddelik usul kontrol listesi, tek tıkla KVKK/PII otomatik maskeleme ve İYUK adli tatil kontrollü RFC 5545 `.ics` / `.md` / `.json` dışa aktarımı.
- **`dosya_hazirlik_denetleyici.py` CLI yetenek yükseltmesi:**
  - `--export-anonymized DOSYA` ile izin dışı e-posta, cep/sabit telefon ve geçerli 11 haneli TCKN desenlerini otomatik maskeleyen `redact_events()` desteği.
  - `--ics DOSYA` ile `4982` (15 iş günü), `TİHEK / Zımni Ret` (30 gün), `İYUK` (60 gün) ve `KDK` (6 ay) sürelerini RFC 5545 takvim hatırlatıcısı olarak dışa aktaran `build_ics_calendar()` desteği.
  - `2577 İYUK m. 8/3` adli tatil (`20 Temmuz–31 Ağustos` → `7 Eylül`) ve hafta sonu kaydırması (`adjust_iyuk_deadline()`).
- **Yeni birim testleri (`tests/test_v6_araclar.py` → 73/73 `unittest`):** `--export-anonymized`, `--ics`, İYUK adli tatil uzatması ve `docs/dosya-denetleyici.html` çevrimdışı/tema bütünlüğü testleri.

### İyileştirildi / Değiştirildi
- **`kontroller.py` performans iyileştirmesi:** `iter_repo_paths()` içinde tüm `.git/` ağacını tarayan `ROOT.rglob("*")` yerine `IGNORED_PARTS` dizinlerini yerinde budayan `os.walk(ROOT)` mimarisine geçilerek doğrulama süresi büyük ölçüde hızlandırıldı.
- **Portal & PWA entegrasyonu:** `docs/index.html`, `docs/en.html`, `docs/kurum-kiyas.html`, `docs/manifest.webmanifest` (`11` → `14` dilekçe düzeltmesi + Dosya Denetleyici kısayolu), `docs/sitemap.xml`, `docs/sw.js` (`v8`), `site_uret.py`, `site_senkronize.py` (`v6.2`), `README.md`, `README.en.md`, `docs/README.md`, `CITATION.cff` (`6.2.0`) ve `.github/workflows/kalite-ve-gizlilik-kontrol.yml` güncellendi.

## [6.1.0] - 2026-12-25

### Eklendi
- **6 yeni editoryal illüstrasyon (`gorseller/` `20 → 26`; `18` Nano Banana `.jpg` + `8` `.svg`):**
  - **Nano Banana (`.jpg`):** `kurumsal-olgunluk-radari.jpg`
  - **Özel Vektör SVG (`16:9`, metin/logo içermeyen, aynı `#0F172A`/`#0D9488`/`#F8FAFC`/`#D97706` palet):** `acik-veri-gozlemevi.svg`, `protokol-ve-credit-studyosu.svg`, `guvencesiz-emek-ve-sozlesme-dengesi.svg`, `yargi-ictihat-ve-hukuki-ilkeler.svg`, `basvuru-otopsisi-ve-kanit-zinciri.svg` *(sunucudaki geçici `HTTP 503` kapasite sınırı nedeniyle deponun `#12–#14` SVG standardına göre üretilmiştir)*.
- **Doğrulanmış birincil kaynak alıntıları antolojisi:** [`kaynakca/dogrulanmis-alintilar-ve-hukuki-ilkeler.md`](./kaynakca/dogrulanmis-alintilar-ve-hukuki-ilkeler.md) (6 tematik bölümde **26+** doğrulanmış alıntı bloğu: Anayasa/`6701`/`6328`/`2547`/`TBK m. 417`/`2025/3`, AYM, Danıştay/İDDK/Uyuşmazlık Mah., Yargıtay, IOA 2022, ALLEA 2023, ICMJE/CRediT, ILO C190/R206, AAMC, TBMM KEFEK, ALO 170, EBSAM, *Nature*).
- **Portal ve çekirdek belge zenginleştirmesi:** `docs/index.html` (6 editoryal kart + doğrulanmış alıntılar bandı), `docs/veri-gozlemevi.html`, `docs/protokol-studyosu.html`, `docs/kurum-kiyas.html`, `README.md`, `README.en.md`, `kaynakca/resmi-raporlar-ve-makaleler.md`, Rapor #16–#17, Uygulama Kiti #6, Başvuru Otopsisi ve Vaka #13–#14 yeni görseller ve doğrulanmış alıntı bloklarıyla güçlendirildi.

### Değiştirildi
- `site_senkronize.py` (`ASSET_FILES` + yeni 6 görsel, `v6.1`), `docs/sw.js` (`v7`), `docs/README.md` (`116` doküman sayfası), `CITATION.cff` (`6.1.0`) ve `README.md` içindeki eski `v4.1` kalıntı satırları tamamen `v6.1` ile eşitlendi.

## [6.0.0] - 2026-12-25

### Eklendi
- **2 yeni sıfır bağımlılıklı Python 3.10+ CLI aracı (`araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/`):**
  - [`protokol_uretici.py`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py): CRediT (14 rol) + ICMJE 4/4 yazarlık matrisi, otomatik hediye/hayalet yazarlık etik denetimi (`--check-ethics`), AAMC danışman–öğrenci mutabakatı (`0–100` güvenlik skoru) ve Devlet/Vakıf Ombudsmanlık yönerge uyarlayıcısı.
  - [`dosya_hazirlik_denetleyici.py`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dosya_hazirlik_denetleyici.py): Olay günlüğü JSON/CSV dosyalarında kronoloji, yazılı kanıt, EBYS, izinsiz kayıt riski, `4982`/`6701`/`İYUK`/`KDK` süreleri ve `--anonymize-check` PII taraması.
- **2 yeni %100 çevrimdışı web stüdyosu (`docs/`):**
  - [`docs/protokol-studyosu.html`](./docs/protokol-studyosu.html): Dinamik CRediT/ICMJE matrisi (inline SVG grafik, TR/EN beyan kopyalama, JSON/MD), AAMC mutabakat üreticisi ve Senato/Mütevelli yönerge uyarlayıcısı.
  - [`docs/kurum-kiyas.html`](./docs/kurum-kiyas.html): 5 boyut × 4 gösterge = 20 soruluk `S1–S4` tanılama, canlı inline SVG radar grafiği, 29 doğrulanmış `.edu.tr` üniversite benchmarkı ve otomatik 30/60/90 günlük eylem planlayıcısı.
- **3 yeni kurumsal dilekçe şablonu (`11 → 14`):** Staj/Klinik İkili Kanal ve Güvenli Rotasyon (#12), Yapay Zekâ Tespit Aracı (*AI detector*) Usuli İtiraz (#13) ve Başvuru Sonrası Misilleme / Koruyucu Dondurma *standstill* (#14).
- **Yeni içerik ve rehber genişletmesi (+6 doküman):**
  - Araştırma Raporu **#17**: [`arastirmalar/idari-personel-vakif-ve-sozlesmeli-guvencesizlik-raporu.md`](./arastirmalar/idari-personel-vakif-ve-sozlesmeli-guvencesizlik-raporu.md).
  - Uygulama Kiti **#6**: [`uygulama-rehberleri/etik-arastirma-ekibi-ve-laboratuvar-kurulum-kiti.md`](./uygulama-rehberleri/etik-arastirma-ekibi-ve-laboratuvar-kurulum-kiti.md).
  - Örnek Vakalar **#13–#14**: `vaka-13` (*AI detector* hatalı disiplin suçlaması) ve `vaka-14` (başvuru sonrası misilleme / *standstill*).
  - A4 Hızlı Başvuru Kartları **#13–#14**: `kart-13` (yapay zekâ/dijital gözetim) ve `kart-14` (misilleme acil koruma).
- **Yeni birim test paketi:** [`tests/test_v6_araclar.py`](./tests/test_v6_araclar.py) (**69/69** `unittest` testi).

### Değiştirildi
- [`sozluk-ve-sss.md`](./sozluk-ve-sss.md) **55 → 65 benzersiz kavram** ve **35 → 40 SSS** olarak genişletildi.
- [`hizli-basvuru-kartlari/kaynak-haritasi.md`](./hizli-basvuru-kartlari/kaynak-haritasi.md) **60 → 70 soruya** çıkarıldı (`1–14` dilekçe matrisi).
- [`docs/quiz.html`](./docs/quiz.html) **3 bölüm / 24 soru → 4 bölüm / 32 soru** (Bölüm 4: Önleyici Protokoller, CRediT/ICMJE, Dijital Haklar ve Misilleme Koruması).
- [`site_uret.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_uret.py): `~X dk okuma` rozeti, kod bloklarına tek tıkla çevrimdışı `Kopyala` butonu, arama kutusu için `/` ve `Escape` klavye kısayolları ve üst gezintiye yeni stüdyo bağlantıları (**115 doküman sayfası**).
- [`site_senkronize.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py), [`docs/sw.js`](./docs/sw.js) (`v6`), [`docs/manifest.webmanifest`](./docs/manifest.webmanifest), [`docs/sitemap.xml`](./docs/sitemap.xml), tüm portal sayfaları, `.github/workflows/`, `README.md`, `README.en.md`, `docs/README.md` ve `CITATION.cff` `v6.0.0` sürümüne yükseltildi.

## [5.0.0] - 2026-12-23

### Eklendi
- **Açık Veri Gözlemevi ve canlı birincil API veri çekimi (`veri-setleri/`):**
  - [`veri-setleri/acik_veri_cekici.py`](./veri-setleri/acik_veri_cekici.py): Sıfır bağımlılıklı, PII maskelemeli ve biyolojik *"mobbing"* gürültü süzgeçli **OpenAlex + Europe PMC / PubMed** canlı veri çekici CLI aracı.
  - **6 yeni CSV veri seti + üstveri JSON (`veri-setleri/` toplam 8 CSV / 680 satır):**
    - [`akademik_literatur_openalex.csv`](./veri-setleri/akademik_literatur_openalex.csv) (**191** tekilleştirilmiş hakemli makale, `%80,6` açık erişim)
    - [`literatur_yillik_trend_openalex.csv`](./veri-setleri/literatur_yillik_trend_openalex.csv) (**27** yıllık satır, `2000–2026` arası 4 seri)
    - [`pubmed_akademik_mobbing.csv`](./veri-setleri/pubmed_akademik_mobbing.csv) (**64** Europe PMC / PubMed biyomedikal ve tıp eğitimi makalesi)
    - [`turkiye_universiteleri_acik_envanter.csv`](./veri-setleri/turkiye_universiteleri_acik_envanter.csv) (**242** ROR-doğrulanmış Türkiye yükseköğretim kurumu; **29** doğrulanmış `.edu.tr` politika profili)
    - [`yargi_ictihat_veritabani.csv`](./veri-setleri/yargi_ictihat_veritabani.csv) (**35** yüksek yargı, KDK ve TİHEK kararı/dosyası)
    - [`resmi_sikayet_zaman_serisi.csv`](./veri-setleri/resmi_sikayet_zaman_serisi.csv) (**47** ALO 170, KDK, TİHEK, CİMER, TBMM, YÖK `2025–2026` ve TÜİK satırı)
    - [`veri_cekme_ozeti.json`](./veri-setleri/veri_cekme_ozeti.json) (çekim tarihi ve filtre üstverisi)
- **%100 çevrimdışı interaktif web aracı (`docs/veri-gozlemevi.html` + `docs/gozlemevi-verisi.js`):** 4 inline SVG grafik (2000–2026 trend serisi, üniversite `S2–S4` olgunluk, içtihat merci dağılımı, OpenAlex kategorileri) ve 4 sekmeli arama/filtreleme/sıralama/CSV-JSON indirme gezgini.
- **Yeni araştırma raporu (#16):** [`arastirmalar/bibliyometrik-egilim-ve-acik-veri-analizi.md`](./arastirmalar/bibliyometrik-egilim-ve-acik-veri-analizi.md).
- **Yeni ağsız birim test paketi:** [`tests/test_acik_veri_cekici.py`](./tests/test_acik_veri_cekici.py) (**55/55** `unittest` testi).

### Değiştirildi
- [`arastirmalar/turkiye-universite-politika-ve-birimleri.md`](./arastirmalar/turkiye-universite-politika-ve-birimleri.md) **17 → 29** doğrulanmış `.edu.tr` üniversitesine (`1 S4`, `17 S3`, `11 S2`; `22` devlet, `7` vakıf) genişletildi.
- [`veri-setleri/dogrulanmis_saha_calismalari.csv`](./veri-setleri/dogrulanmis_saha_calismalari.csv) **30 → 44** doğrulanmış kayda (`VS-001`–`VS-044`) çıkarıldı.
- [`veri-setleri/veri_ozetleyici.py`](./veri-setleri/veri_ozetleyici.py) 8 CSV + üstveri JSON doğrulaması ve `--json` çıktısı ile güncellendi.
- [`araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py) artık `docs/gozlemevi-verisi.js` dosyasını da deterministik üretiyor (`v5.0`).
- [`docs/sw.js`](./docs/sw.js) (`v5`), [`docs/manifest.webmanifest`](./docs/manifest.webmanifest), [`docs/sitemap.xml`](./docs/sitemap.xml), tüm portal gezinme çubukları, [`site_uret.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_uret.py) (**109 doküman sayfası**), `.github/workflows/kalite-ve-gizlilik-kontrol.yml`, `README.md`, `README.en.md`, `docs/README.md` ve `CITATION.cff` `v5.0.0` sürümüne güncellendi.

## [4.1.0] - 2026-12-21

### Eklendi
- **+15 yeni derinlemesine doküman (`docs/s/` 93 → 108 sayfa):**
  - **2 yeni araştırma raporu (#14–#15):** [`uzaktan-egitim-yapay-zeka-ve-dijital-gozetim-mobbingi.md`](./arastirmalar/uzaktan-egitim-yapay-zeka-ve-dijital-gozetim-mobbingi.md) (*Bağlantıyı Kesme Hakkı*, KVKK/TCK gözetim sınırları, yapay zekâ tespit aracı itiraz protokolü) ve [`staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md`](./arastirmalar/staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md) (tıp/klinik, öğretmenlik ve mühendislik stajlarında yetki boşluğu, `3308`/`5510`/`6331`).
  - **4 yeni örnek vaka çalışması (`vaka-09`–`vaka-12`):** Tıp asistanı nöbet/kıdem baskısı, bursiyer angaryası ve erişim kesintisi, uluslararası öğrenci dil/idari dışlama ve akran grup projesi sömürüsü + itiraf sayfası.
  - **2 yeni rol rehberi (#6–#7):** [`uluslararasi-ogrenci-ve-akademisyen-rehberi.md`](./rol-rehberleri/uluslararasi-ogrenci-ve-akademisyen-rehberi.md) (EN Quick Reference dahil) ve [`idari-ve-destek-personeli-ozel-rehberi.md`](./rol-rehberleri/idari-ve-destek-personeli-ozel-rehberi.md) (`4/A`, `4/B`, `4/D`, vakıf idari).
  - **3 yeni A4 hızlı başvuru kartı (`kart-10`–`kart-12`):** Uluslararası öğrenci/akademisyen (TR+EN), tıp/sağlık asistanı ve dijital zorbalık/ifşa acil eylem.
  - **2 yeni eğitim/atölye modülü (#4–#5):** [`yonetici-ve-kurul-uyesi-tarafsiz-inceleme-modulu.md`](./egitim-ve-atolye/yonetici-ve-kurul-uyesi-tarafsiz-inceleme-modulu.md) (90 dk) ve [`dijital-kampus-guvenligi-ve-kvkk-atolyesi.md`](./egitim-ve-atolye/dijital-kampus-guvenligi-ve-kvkk-atolyesi.md) (75 dk).
  - **2 yeni çözüm tasarımı (#6–#7):** [`misilleme-karsiti-izleme-ve-koruma-protokolu.md`](./cozum-tasarimlari/misilleme-karsiti-izleme-ve-koruma-protokolu.md) (30/60/180 gün izleme + koruyucu dondurma kalkanı) ve [`staj-ve-laboratuvar-guvenli-calisma-protokolu.md`](./cozum-tasarimlari/staj-ve-laboratuvar-guvenli-calisma-protokolu.md).

### Değiştirildi
- [`sozluk-ve-sss.md`](./sozluk-ve-sss.md) **41 → 55 kavram** ve **25 → 35 SSS** olacak şekilde genişletildi (25. sorudaki MIT lisans kapsamı eşitlendi).
- [`hizli-basvuru-kartlari/kaynak-haritasi.md`](./hizli-basvuru-kartlari/kaynak-haritasi.md) **46 → 60** soruya çıkarıldı ve Rol × Statü × Araç matrisine Kart 10–12 eklendi.
- [`arastirmalar/README.md`](./arastirmalar/README.md) içinde 7. raporun `AD-01`–`AD-05` açıklaması `AD-01`–`AD-07` olarak düzeltildi.
- Portal, indeksler, `README.md`, `README.en.md`, `CITATION.cff` ve `site_senkronize.py` (`v4.1`) senkronize edildi.

## [4.0.0] - 2026-12-21

### Eklendi
- **3 yeni %100 çevrimdışı web aracı ve İngilizce portal (`docs/`):**
  - [`docs/dilekce-araci.html`](./docs/dilekce-araci.html): RAM içi çalışan 11 kurumsal dilekçe iskeleti + 12 yazılı teyit/sınır koyma e-postası üreticisi, canlı KVKK/PII ve EBYS ön kontrol paneli.
  - [`docs/iklim-analiz.html`](./docs/iklim-analiz.html): Tarayıcı içi CSV kampüs iklim anketi analiz aracı (`k >= 10` birincil/ikincil bastırma, Cronbach α, R-7 IQR, SVG grafik) ve yıllık şeffaflık raporu JSON şema/sızıntı doğrulayıcısı.
  - [`docs/sure-hesaplayici.html`](./docs/sure-hesaplayici.html): `2577 İYUK`, `6328 KDK`, `6701 TİHEK`, `4982` ve `2547 m. 53/C` süre/zamanaşımı hesaplayıcısı ve RFC 5545 `.ics` takvim hatırlatıcısı üreticisi.
  - [`docs/en.html`](./docs/en.html): Uluslararası araştırmacılar ve ombudsman ağları için İngilizce web portalı.
- **Şeffaflık raporu doğrulayıcı CLI ve testleri:**
  - [`seffaflik_raporu_dogrulayici.py`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_dogrulayici.py) (JSON şema + çapraz tablo ikincil bastırma sızıntısı denetimi).
  - [`tests/test_seffaflik_dogrulayici.py`](./tests/test_seffaflik_dogrulayici.py) birim test paketi.
- **Yeni araştırma raporu (#13) ve uygulama kiti (#5):**
  - [`arastirmalar/akademik-etik-yazarlik-ve-proje-siddeti-raporu.md`](./arastirmalar/akademik-etik-yazarlik-ve-proje-siddeti-raporu.md) (`2547 m. 53/A`, YÖK/TÜBİTAK etik, ICMJE, NISO CRediT, ALLEA 2023, COPE).
  - [`uygulama-rehberleri/yillik-seffaflik-raporu-hazirlama-kilavuzu.md`](./uygulama-rehberleri/yillik-seffaflik-raporu-hazirlama-kilavuzu.md) (6 aşamalı ombudsmanlık yıllık rapor SOP'u).
- **Çapraz platform satır sonu tutarlılığı:** `.gitattributes` (`eol=lf`) eklendi.

### Değiştirildi
- [`site_senkronize.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py) artık `docs/sablon-verisi.js` paketini de deterministik üretiyor (`surum: v4.0`) ve metin dosyalarında CRLF/LF toleranslı `--check` yapıyor.
- [`site_uret.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_uret.py) tüm `docs/s/` sayfalarına manuel koyu/açık tema anahtarı (`data-theme`), yeni araç bağlantıları, `<details>`/`<summary>` desteği ve CRLF/LF toleranslı `--check` kazandı (**93 doküman sayfası**).
- [`docs/index.html`](./docs/index.html), [`docs/sw.js`](./docs/sw.js) (`v4`), [`docs/manifest.webmanifest`](./docs/manifest.webmanifest) (`shortcuts`), [`docs/sitemap.xml`](./docs/sitemap.xml), [`README.md`](./README.md), [`README.en.md`](./README.en.md), [`CITATION.cff`](./CITATION.cff) ve GitHub Actions iş akışları `v4.0.0` sürümüne güncellendi.

## [3.0.0] - 2026-12-21

### Eklendi
- Sıfır bağımlılıklı Markdown → HTML statik site üreticisi [`site_uret.py`](./araclar-ve-sablonlar/dogrulama-araclari/site_uret.py) ve Türkçe karakter duyarsız tam metin aramalı **91 sayfalık** [`docs/s/`](./docs/s/index.html) doküman sitesi (`docs/s/arama-indeksi.js`, `docs/assets/gorseller/`).
- [`docs/index.html`](./docs/index.html) PWA ve erişilebilirlik yükseltmesi: manuel koyu/açık tema anahtarı, `skip-link`, `@media print`, `prefers-reduced-motion`, Open Graph/Twitter meta, [`docs/manifest.webmanifest`](./docs/manifest.webmanifest), [`docs/icon.svg`](./docs/icon.svg), [`docs/sw.js`](./docs/sw.js), [`docs/offline.html`](./docs/offline.html), [`docs/404.html`](./docs/404.html), [`docs/robots.txt`](./docs/robots.txt) ve [`docs/sitemap.xml`](./docs/sitemap.xml).
- %100 çevrimdışı iki yeni interaktif web aracı: [`docs/karar-agaci.html`](./docs/karar-agaci.html) (7 statü × 9 olay = **63 benzersiz sonuç**) ve [`docs/quiz.html`](./docs/quiz.html) (3 bölüm × 8 soru = **24 soruluk Bilgi Sınavı**).
- [`ornek-vaka-calismalari/`](./ornek-vaka-calismalari/README.md) altında 8 tamamen kurgusal, anonim, uçtan uca örnek vaka çalışması (`vaka-01`–`vaka-08`).
- [`hizli-basvuru-kartlari/`](./hizli-basvuru-kartlari/README.md) altında 9 yazdırılabilir tek sayfalık A4 hızlı başvuru kartı (`kart-01`–`kart-09`) ve 46 soruluk [`kaynak-haritasi.md`](./hizli-basvuru-kartlari/kaynak-haritasi.md).
- Açık kaynak sağlığı ve yönetişim dosyaları: [`SECURITY.md`](./SECURITY.md), [`SUPPORT.md`](./SUPPORT.md), `.github/CODEOWNERS`, `.github/dependabot.yml`, `.github/release.yml`, [`.github/ISSUE_TEMPLATE/veri-duzeltme.yml`](./.github/ISSUE_TEMPLATE/veri-duzeltme.yml).
- Haftalık harici bağlantı sağlık denetimi aracı [`harici_link_kontrol.py`](./araclar-ve-sablonlar/dogrulama-araclari/harici_link_kontrol.py) ve [`.github/workflows/harici-link-kontrol.yml`](./.github/workflows/harici-link-kontrol.yml) iş akışı.
- Yeni birim testleri: [`tests/test_site_uret.py`](./tests/test_site_uret.py) ve [`tests/test_harici_link.py`](./tests/test_harici_link.py).

### Değiştirildi
- [`README.md`](./README.md), [`README.en.md`](./README.en.md), [`docs/README.md`](./docs/README.md) ve [`CITATION.cff`](./CITATION.cff) `v3.0.0` sürümüne ve canlıportal bağlantılarına güncellendi.
- [`.github/workflows/kalite-ve-gizlilik-kontrol.yml`](./.github/workflows/kalite-ve-gizlilik-kontrol.yml) içine `site_uret.py --check` ve `harici_link_kontrol.py --list-only` eklendi; [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) `paths` filtreleri genişletildi.

## [2.0.0] - 2026-12-21

### Eklendi
- Akademik atıf üstverisi için CFF 1.2.0 formatında [`CITATION.cff`](./CITATION.cff) dosyası.
- Depo tarihçesini ve gerçek dosya/özellik kapsamını izleyen [`CHANGELOG.md`](./CHANGELOG.md) dosyası.
- Uluslararası araştırmacılar ve katkıcılar için anonimleştirme/KVKK kontrol listesi, kaynak doğrulama standartları, PR akışı ve yerel doğrulama komutlarını içeren [`CONTRIBUTING.en.md`](./CONTRIBUTING.en.md) rehberi.

## [1.1.0] - 2026-12-21

### Eklendi
- [`saha-istihbarati/`](./saha-istihbarati/README.md) altında 8 saha istihbaratı raporu:
  - [`resmi-sikayet-istatistikleri.md`](./saha-istihbarati/resmi-sikayet-istatistikleri.md)
  - [`basina-yansimis-vakalar-analizi.md`](./saha-istihbarati/basina-yansimis-vakalar-analizi.md)
  - [`ogrenci-sikayet-ve-yorum-analizi.md`](./saha-istihbarati/ogrenci-sikayet-ve-yorum-analizi.md)
  - [`akademisyen-ve-asistan-tanikliklari.md`](./saha-istihbarati/akademisyen-ve-asistan-tanikliklari.md)
  - [`idari-personel-ve-kirilgan-gruplar-raporu.md`](./saha-istihbarati/idari-personel-ve-kirilgan-gruplar-raporu.md)
  - [`saha-anketleri-ve-nicel-bulgular.md`](./saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md)
  - [`dijital-sikayet-ve-kampus-dinamikleri.md`](./saha-istihbarati/dijital-sikayet-ve-kampus-dinamikleri.md)
  - [`basvuru-basari-ve-basarisizlik-otopsisi.md`](./saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md)
- [`veri-setleri/`](./veri-setleri/README.md) altında doğrulanmış açık veri setleri ve sıfır bağımlılıklı doğrulama aracı:
  - [`dogrulanmis_saha_calismalari.csv`](./veri-setleri/dogrulanmis_saha_calismalari.csv)
  - [`oruntu_frekans_ve_risk_haritasi.csv`](./veri-setleri/oruntu_frekans_ve_risk_haritasi.csv)
  - [`veri_ozetleyici.py`](./veri-setleri/veri_ozetleyici.py)

### Değiştirildi
- [`vaka-taksonomisi/`](./vaka-taksonomisi/README.md) dört eksendeki örüntü kodu sayısı **22 → 30** (`OA-01..08`, `AA-01..08`, `AD-01..07`, `ID-01..07`) olacak şekilde genişletildi.
- [`araclar-ve-sablonlar/dilekce-iskeletleri.md`](./araclar-ve-sablonlar/dilekce-iskeletleri.md) dosyasına 9. dilekçe iskeleti (`2547 m. 13/b-4`) eklendi.
- [`hukuki-ve-idari-rehber/basvuru-yol-haritasi.md`](./hukuki-ve-idari-rehber/basvuru-yol-haritasi.md) başvuru otopsisi kontrol bağlantılarıyla güncellendi.
- [`araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html) 30 örüntü koduyla senkronize edildi.
- [`.github/workflows/kalite-ve-gizlilik-kontrol.yml`](./.github/workflows/kalite-ve-gizlilik-kontrol.yml) içine `veri_ozetleyici.py` smoke testi eklendi; [`README.md`](./README.md) ve [`README.en.md`](./README.en.md) güncellendi.

## [1.0.0] - 2026-12-21

### Eklendi
- [`rol-rehberleri/`](./rol-rehberleri/README.md) altında 5 rol bazlı rehber (`lisans-ogrencisi-rehberi.md`, `lisansustu-ve-arastirma-gorevlisi-rehberi.md`, `akademisyen-ve-idari-personel-rehberi.md`, `tanik-ve-destekci-rehberi.md`, `yonetici-ve-bolum-baskani-rehberi.md`).
- [`egitim-ve-atolye/`](./egitim-ve-atolye/README.md) altında 3 atölye ve eğitim modülü (`oryantasyon-hak-ve-sinir-modulu.md`, `seyirci-mudahale-atolyesi.md`, `etik-mentorluk-ve-danismanlik-modulu.md`).
- [`araclar-ve-sablonlar/`](./araclar-ve-sablonlar/ornek-universite-yonergesi.md) altında kurumsal şablonlar:
  - [`ornek-universite-yonergesi.md`](./araclar-ve-sablonlar/ornek-universite-yonergesi.md)
  - [`danisman-ogrenci-mutabakat-metni.md`](./araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md)
  - [`proje-yazarlik-ve-katki-protokolu.md`](./araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)
  - [`iletisim-ve-sinir-koyma-sablonlari.md`](./araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md)
- [`araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md) paketi:
  - [`seffaflik_raporu_sema.json`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/seffaflik_raporu_sema.json)
  - [`ornek_seffaflik_raporu.json`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json)
  - [`ornek_ombudsmanlik_ozet.csv`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_ombudsmanlik_ozet.csv)
  - [`ornek_iklim_anketi_ozet.csv`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv)
  - [`iklim_analiz.py`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py) (`k >= 10` bastırma, Cronbach α, medyan/IQR)
  - [`cevrimdisi-olay-gunlugu-ve-tani-araci.html`](./araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html)
- 11. araştırma raporu: [`arastirmalar/disiplin-bazli-risk-analizleri.md`](./arastirmalar/disiplin-bazli-risk-analizleri.md).
- [`sozluk-ve-sss.md`](./sozluk-ve-sss.md) (41 kavramlık sözlük ve 25 SSS) ve uluslararası özet [`README.en.md`](./README.en.md).
- [`gorseller/`](./gorseller/README.md) altında 6 yeni görsel: `acik-veri-ve-k-anonimlik.jpg`, `danismanlik-mutabakat-koprusu.jpg`, `mevzuat-ve-reform-mimarisi.jpg`, `disiplinler-arasi-kampus.svg`, `rol-rehberleri-pusula.svg`, `seyirci-mudahalesi-dayanisma.svg`.

### Değiştirildi
- [`araclar-ve-sablonlar/dilekce-iskeletleri.md`](./araclar-ve-sablonlar/dilekce-iskeletleri.md) genişletildi; [`cozum-tasarimlari/ombudsmanlik-modeli.md`](./cozum-tasarimlari/ombudsmanlik-modeli.md) ve [`araclar-ve-sablonlar/kampus-iklim-anketi.md`](./araclar-ve-sablonlar/kampus-iklim-anketi.md) açık veri araçlarıyla ilişkilendirildi.
- [`araclar-ve-sablonlar/dogrulama-araclari/kontroller.py`](./araclar-ve-sablonlar/dogrulama-araclari/kontroller.py) JSON ve çevrimdışı HTML kontrolleriyle, [`.github/workflows/kalite-ve-gizlilik-kontrol.yml`](./.github/workflows/kalite-ve-gizlilik-kontrol.yml) `iklim_analiz.py` smoke testleriyle güçlendirildi.

## [0.4.0] - 2026-12-21

### Eklendi
- [`arastirmalar/`](./arastirmalar/README.md) altında 10 araştırma raporu:
  - [`turkiye-akademik-literatur-taramasi.md`](./arastirmalar/turkiye-akademik-literatur-taramasi.md)
  - [`yargi-kararlari-ve-ictihat-analizi.md`](./arastirmalar/yargi-kararlari-ve-ictihat-analizi.md)
  - [`kdk-ve-tihek-emsal-kararlari.md`](./arastirmalar/kdk-ve-tihek-emsal-kararlari.md)
  - [`turkiye-universite-politika-ve-birimleri.md`](./arastirmalar/turkiye-universite-politika-ve-birimleri.md)
  - [`uluslararasi-modeller-ve-kiyaslama.md`](./arastirmalar/uluslararasi-modeller-ve-kiyaslama.md)
  - [`lisansustu-ve-arastirma-gorevlisi-raporu.md`](./arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md)
  - [`akran-ve-dijital-zorbalik-raporu.md`](./arastirmalar/akran-ve-dijital-zorbalik-raporu.md)
  - [`psikolojik-etki-ve-kurumsal-maliyet.md`](./arastirmalar/psikolojik-etki-ve-kurumsal-maliyet.md)
  - [`politika-ve-mevzuat-reform-onerileri.md`](./arastirmalar/politika-ve-mevzuat-reform-onerileri.md)
  - [`olcum-metodolojisi-ve-acik-veri-standardi.md`](./arastirmalar/olcum-metodolojisi-ve-acik-veri-standardi.md)
- [`gorseller/`](./gorseller/README.md) dizini ve 8 editoryal illüstrasyon (`hero-akademik-ayna.jpg`, `dort-iliski-ekseni.jpg`, `kok-neden-buzdagi.jpg`, `cozum-mimarisi-ombudsman.jpg`, `hukuki-yol-haritasi.jpg`, `suskunluk-sarmali.jpg`, `acik-arsiv-ve-kampus-iklimi.jpg`, `seffaf-degerlendirme-ve-es-danismanlik.jpg`).

### Değiştirildi
- [`kaynakca/resmi-raporlar-ve-makaleler.md`](./kaynakca/resmi-raporlar-ve-makaleler.md), kök neden analizleri, çözüm tasarımları ve [`README.md`](./README.md) araştırma raporları ve görsellerle çapraz bağlandı.
- [`araclar-ve-sablonlar/dogrulama-araclari/kontroller.py`](./araclar-ve-sablonlar/dogrulama-araclari/kontroller.py) görsel dosyası doğrulama kontrolleriyle güncellendi.

## [0.3.0] - 2026-12-21

### Eklendi
- Birincil kaynakça: [`kaynakca/resmi-raporlar-ve-makaleler.md`](./kaynakca/resmi-raporlar-ve-makaleler.md).
- Ölçüm ve başvuru şablonları: [`araclar-ve-sablonlar/kampus-iklim-anketi.md`](./araclar-ve-sablonlar/kampus-iklim-anketi.md) ve [`araclar-ve-sablonlar/dilekce-iskeletleri.md`](./araclar-ve-sablonlar/dilekce-iskeletleri.md).
- Çözüm protokolleri: [`cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md`](./cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) ve [`cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md`](./cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md).
- Sistem diyagramları: [`kok-neden-analizi/nedensellik-diyagramlari/ishikawa-balik-kilcigi.md`](./kok-neden-analizi/nedensellik-diyagramlari/ishikawa-balik-kilcigi.md) ve [`kok-neden-analizi/nedensellik-diyagramlari/geri-bildirim-donguleri.md`](./kok-neden-analizi/nedensellik-diyagramlari/geri-bildirim-donguleri.md).
- Sıfır bağımlılıklı kalite ve gizlilik doğrulama aracı ([`araclar-ve-sablonlar/dogrulama-araclari/kontroller.py`](./araclar-ve-sablonlar/dogrulama-araclari/kontroller.py) ve [`README.md`](./araclar-ve-sablonlar/dogrulama-araclari/README.md)).
- GitHub Issue/PR şablonları ([`.github/ISSUE_TEMPLATE/config.yml`](./.github/ISSUE_TEMPLATE/config.yml), [`oruntu-bildirimi.yml`](./.github/ISSUE_TEMPLATE/oruntu-bildirimi.yml), [`cozum-onerisi.yml`](./.github/ISSUE_TEMPLATE/cozum-onerisi.yml), [`.github/PULL_REQUEST_TEMPLATE.md`](./.github/PULL_REQUEST_TEMPLATE.md)) ve CI iş akışı ([`.github/workflows/kalite-ve-gizlilik-kontrol.yml`](./.github/workflows/kalite-ve-gizlilik-kontrol.yml)).

## [0.2.0] - 2026-12-21

### Eklendi
- Dört ilişki ekseninde yapılandırılmış vaka taksonomisi ([`vaka-taksonomisi/README.md`](./vaka-taksonomisi/README.md)):
  - [`ogrenci-akademisyen.md`](./vaka-taksonomisi/ogrenci-akademisyen.md)
  - [`akademisyen-akademisyen.md`](./vaka-taksonomisi/akademisyen-akademisyen.md)
  - [`akran-ve-dijital-zorbalik.md`](./vaka-taksonomisi/akran-ve-dijital-zorbalik.md)
  - [`idari-surecler.md`](./vaka-taksonomisi/idari-surecler.md)
- Hukuki ve idari rehberler:
  - [`hukuki-ve-idari-rehber/basvuru-yol-haritasi.md`](./hukuki-ve-idari-rehber/basvuru-yol-haritasi.md)
  - [`hukuki-ve-idari-rehber/mevzuat-ozeti.md`](./hukuki-ve-idari-rehber/mevzuat-ozeti.md) (`2025/3` sayılı Cumhurbaşkanlığı Genelgesi dahil)
  - [`hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md`](./hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)

## [0.1.0] - 2026-12-21

### Eklendi
- Depo kimliği ve yönetişim belgeleri: [`README.md`](./README.md), [`CONTRIBUTING.md`](./CONTRIBUTING.md), [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md), [`LICENSE`](./LICENSE) (çift lisans: CC BY-SA 4.0 & MIT), [`.gitignore`](./.gitignore).
- Temel kök neden analizleri: [`kok-neden-analizi/makro-yapisal-faktorler.md`](./kok-neden-analizi/makro-yapisal-faktorler.md) ve [`kok-neden-analizi/mikro-davranissal-faktorler.md`](./kok-neden-analizi/mikro-davranissal-faktorler.md).
- Temel çözüm tasarımları: [`cozum-tasarimlari/ombudsmanlik-modeli.md`](./cozum-tasarimlari/ombudsmanlik-modeli.md), [`cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md`](./cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) ve [`cozum-tasarimlari/topluluk-davranis-kurallari.md`](./cozum-tasarimlari/topluluk-davranis-kurallari.md).
- Standart kişisel olay kayıt şablonu: [`araclar-ve-sablonlar/olay-gunlugu-sablonu.md`](./araclar-ve-sablonlar/olay-gunlugu-sablonu.md).
