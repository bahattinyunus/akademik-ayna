# akademik-ayna Statik Web Portalı (`docs/`)

**Canlı Adresler:**
- Ana Portal (TR): [https://bahattinyunus.github.io/akademik-ayna/](https://bahattinyunus.github.io/akademik-ayna/)
- Dosya Hazırlık & Otopsi Stüdyosu (`v6.2`): [https://bahattinyunus.github.io/akademik-ayna/dosya-denetleyici.html](https://bahattinyunus.github.io/akademik-ayna/dosya-denetleyici.html)
- Açık Veri Gözlemevi: [https://bahattinyunus.github.io/akademik-ayna/veri-gozlemevi.html](https://bahattinyunus.github.io/akademik-ayna/veri-gozlemevi.html)
- Protokol & Mutabakat Stüdyosu (`v6.0`): [https://bahattinyunus.github.io/akademik-ayna/protokol-studyosu.html](https://bahattinyunus.github.io/akademik-ayna/protokol-studyosu.html)
- Kurumsal Olgunluk & Kıyas (`v6.0`): [https://bahattinyunus.github.io/akademik-ayna/kurum-kiyas.html](https://bahattinyunus.github.io/akademik-ayna/kurum-kiyas.html)
- International Overview (EN): [https://bahattinyunus.github.io/akademik-ayna/en.html](https://bahattinyunus.github.io/akademik-ayna/en.html)
- Tüm Dokümanlar & Türkçe Tam Metin Arama: [https://bahattinyunus.github.io/akademik-ayna/s/index.html](https://bahattinyunus.github.io/akademik-ayna/s/index.html)
- Dilekçe & Teyit Stüdyosu: [https://bahattinyunus.github.io/akademik-ayna/dilekce-araci.html](https://bahattinyunus.github.io/akademik-ayna/dilekce-araci.html)
- İklim Anketi & k-Anonimlik Lab: [https://bahattinyunus.github.io/akademik-ayna/iklim-analiz.html](https://bahattinyunus.github.io/akademik-ayna/iklim-analiz.html)
- Süre & Zamanaşımı Hesaplayıcı (`.ics`): [https://bahattinyunus.github.io/akademik-ayna/sure-hesaplayici.html](https://bahattinyunus.github.io/akademik-ayna/sure-hesaplayici.html)
- Hangi Yol? Karar Ağacı: [https://bahattinyunus.github.io/akademik-ayna/karar-agaci.html](https://bahattinyunus.github.io/akademik-ayna/karar-agaci.html)
- Bilgi Sınavı: [https://bahattinyunus.github.io/akademik-ayna/quiz.html](https://bahattinyunus.github.io/akademik-ayna/quiz.html)
- Çevrimdışı Olay Günlüğü ve Tanı Aracı: [https://bahattinyunus.github.io/akademik-ayna/arac.html](https://bahattinyunus.github.io/akademik-ayna/arac.html)

Bu klasör, **akademik-ayna** projesinin GitHub Pages üzerinden yayınlanan PWA destekli statik web portalını barındırır (`docs/.nojekyll` ile Jekyll işlemesi devre dışıdır).

## İçerik

- `docs/index.html` — PWA destekli (koyu/açık tema, `manifest.webmanifest`, `sw.js` `v8`, `offline.html`) ana portal: doğrulanmış SVG istatistik panosu, 7 editoryal görsel, doğrulanmış alıntılar bandı, 30 örüntü kodu gezgini ve `S1–S4` birim olgunluk ölçeri.
- `docs/dosya-denetleyici.html` — `dosya_hazirlik_denetleyici.py` aracının %100 çevrimdışı, RAM içi web stüdyosu: `.json`/`.csv` olay günlüğü yükleme veya canlı tablo düzenleme, `0–100` SVG hazırlık göstergesi, 7 ölçütlü puanlama, tek tıkla KVKK/PII maskeleme ve İYUK adli tatil kontrollü RFC 5545 `.ics` dışa aktarımı.
- `docs/protokol-studyosu.html` — %100 çevrimdışı CRediT (14 rol) + ICMJE yazarlık matrisi, AAMC danışman–öğrenci mutabakatı ve Devlet/Vakıf Ombudsmanlık yönerge uyarlayıcısı.
- `docs/kurum-kiyas.html` — 20 göstergeli `S1–S4` kurumsal olgunluk tanılama, canlı inline SVG radar grafiği, 29 `.edu.tr` benchmark ve 30/60/90 günlük eylem planlayıcısı.
- `docs/veri-gozlemevi.html` — `docs/gozlemevi-verisi.js` tabanlı, %100 çevrimdışı **Açık Veri Gözlemevi**: 4 etkileşimli SVG grafik ve 4 sekmede OpenAlex (`191`), PubMed (`64`), `2000–2026` trend (`27`), ROR üniversite envanteri (`242`, `29` `.edu.tr` denetimli), `35` içtihat ve `47` resmî zaman serisi gezgini (CSV/JSON indirme destekli).
- `docs/gozlemevi-verisi.js` — `site_senkronize.py` ile deterministik üretilen sıkıştırılmış gözlemevi veri paketi.
- `docs/en.html` — Uluslararası araştırmacılar, ombudsman ağları ve yabancı öğrenci/akademisyenler için %100 çevrimdışı İngilizce portal.
- `docs/dilekce-araci.html` — `docs/sablon-verisi.js` tabanlı, %100 yerel (RAM içi) **14** kurumsal dilekçe + 12 yazılı teyit e-postası üretici ve KVKK/EBYS ön kontrol stüdyosu.
- `docs/iklim-analiz.html` — Tarayıcı içi CSV kampüs iklim anketi analiz aracı (`k >= 10` birincil/ikincil bastırma, Cronbach α, R-7 IQR, SVG grafik) ve yıllık şeffaflık raporu JSON şema/sızıntı doğrulayıcısı.
- `docs/sure-hesaplayici.html` — İYUK, KDK, TİHEK, 4982 ve 2547 m. 53/C için süre/zamanaşımı hesaplayıcısı ve RFC 5545 `.ics` takvim hatırlatıcısı üreticisi.
- `docs/s/` — `site_uret.py` ile üretilen **116 doküman sayfası** (koyu/açık tema anahtarı, okuma süresi rozeti ve kod kopyalama butonu dahil) ve Türkçe karakter duyarsız tam metin arama (`/` kısayolu).
- `docs/sablon-verisi.js` — `site_senkronize.py` ile deterministik üretilen **14** dilekçe, 12 iletişim şablonu, örnek iklim CSV'si ve örnek şeffaflık raporu JSON paketi.
- `docs/karar-agaci.html` — 7 statü × 9 olay = **63 benzersiz sonuç** içeren çevrimdışı karar ağacı (`.md` indirme ve yazdırma destekli).
- `docs/quiz.html` — 4 bölüm × 8 soru = **32 soruluk** çevrimdışı bilgi sınavı.
- `docs/arac.html` — `araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html` dosyasının yayın için senkronize edilmiş kopyasıdır. %100 çevrimdışı çalışan olay günlüğü oluşturucu, statü bazlı başvuru yolu yönlendirici ve anonimleştirme / PII ön kontrol aracıdır.

## Yerelde Önizleme

Herhangi bir paket kurulumu gerekmeden Python'un yerleşik HTTP sunucusuyla portalı yerelde görüntüleyebilirsiniz:

```bash
python -m http.server -d docs 8000
```

Ardından tarayıcınızda `http://localhost:8000` adresini açın (`docs/arac.html` için `http://localhost:8000/arac.html`).

## Senkronizasyon ve Doğrulama

Veri setlerinde (`veri-setleri/`), görsellerde (`gorseller/`) veya kaynak araç dosyasında (`araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html`) değişiklik yaptığınızda `docs/` içeriğini güncellemek için:

```bash
python araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py
```

`docs/` klasörünün kaynak dosyalarla güncel ve tutarlı olup olmadığını değişiklik yapmadan doğrulamak için:

```bash
python araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py --check
python araclar-ve-sablonlar/dogrulama-araclari/site_uret.py
python araclar-ve-sablonlar/dogrulama-araclari/site_uret.py --check
```

## GitHub Pages Etkinleştirme ve Otomatik Dağıtım

Depo sahibi olarak GitHub Pages yayınını bir kez etkinleştirmek için:

1. GitHub deposunda **Settings → Pages** bölümüne gidin.
2. **Build and deployment** altında **Source: GitHub Actions** seçeneğini işaretleyin.

Etkinleştirmenin ardından `.github/workflows/pages.yml` iş akışı şu durumlarda `docs/` klasörünü otomatik olarak dağıtır:

- `main` dalına şu yollarda yapılan `push` işlemlerinde:
  - `docs/**`
  - `veri-setleri/**`
  - `gorseller/**`
  - `araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/cevrimdisi-olay-gunlugu-ve-tani-araci.html`
  - `araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py`
  - `.github/workflows/pages.yml`
- **Actions → GitHub Pages Dagitimi → Run workflow** üzerinden manuel tetiklemede (`workflow_dispatch`).

> **Not:** Dağıtım iş akışı yalnızca mevcut `docs/` içeriğini yayınlar; veri veya araç değişikliklerini göndermeden önce senkronizasyon betiğini çalıştırıp `--check` ile doğrulayın.

## Gizlilik ve Sıfır Bağımlılık İlkeleri

- **Sıfır harici bağımlılık:** Harici CDN, yazı tipi, CSS/JS kütüphanesi veya uzak API çağrısı kullanılmaz; tüm dosyalar yerel ve çevrimdışı çalışacak biçimde hazırlanır.
- **Sıfır izleyici ve çerez:** Analitik betiği, reklam ağı, üçüncü taraf izleyici veya çerez içermez.
- **Yerel işleme ve gizlilik:** `docs/arac.html` içindeki tüm işlemler tamamen kullanıcının tarayıcısında gerçekleşir; hiçbir veri dış sunuculara gönderilmez. Portalda ve örnek dosyalarda kişisel veri (PII) bulundurulmaz.
