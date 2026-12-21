# akademik-ayna Statik Web Portalı (`docs/`)

**Canlı Adresler:**
- Ana Portal: [https://bahattinyunus.github.io/akademik-ayna/](https://bahattinyunus.github.io/akademik-ayna/)
- Tüm Dokümanlar & Türkçe Tam Metin Arama: [https://bahattinyunus.github.io/akademik-ayna/s/index.html](https://bahattinyunus.github.io/akademik-ayna/s/index.html)
- Hangi Yol? Karar Ağacı: [https://bahattinyunus.github.io/akademik-ayna/karar-agaci.html](https://bahattinyunus.github.io/akademik-ayna/karar-agaci.html)
- Bilgi Sınavı: [https://bahattinyunus.github.io/akademik-ayna/quiz.html](https://bahattinyunus.github.io/akademik-ayna/quiz.html)
- Çevrimdışı Olay Günlüğü ve Tanı Aracı: [https://bahattinyunus.github.io/akademik-ayna/arac.html](https://bahattinyunus.github.io/akademik-ayna/arac.html)

Bu klasör, **akademik-ayna** projesinin GitHub Pages üzerinden yayınlanan PWA destekli statik web portalını barındırır (`docs/.nojekyll` ile Jekyll işlemesi devre dışıdır).

## İçerik

- `docs/index.html` — PWA destekli (koyu/açık tema, `manifest.webmanifest`, `sw.js`, `offline.html`) ana portal: doğrulanmış SVG istatistik panosu, 30 örüntü kodu gezgini ve `S1–S4` birim olgunluk ölçeri.
- `docs/s/` — `site_uret.py` ile üretilen **91 doküman sayfası** ve Türkçe karakter duyarsız tam metin arama (`docs/s/arama-indeksi.js`).
- `docs/karar-agaci.html` — 7 statü × 9 olay = **63 benzersiz sonuç** içeren çevrimdışı karar ağacı (`.md` indirme ve yazdırma destekli).
- `docs/quiz.html` — 3 bölüm × 8 soru = **24 soruluk** çevrimdışı bilgi sınavı.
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
