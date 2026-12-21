# Doğrulanmış Açık Veri Setleri (`veri-setleri/`)

Bu dizin, `saha-istihbarati/` raporlarından derlenen **doğrulanmış resmî şikâyet istatistiklerini**, **geniş örneklemli saha anketlerini** ve **`akademik-ayna` 30 örüntü kodlu risk/çözüm eşleştirme haritasını** makinece okunabilir CSV formatında ve sıfır bağımlılıklı bir Python özetleyici aracıyla sunar.

> **Gizlilik ve Doğruluk Garantisi:** Tüm satırlarda **sıfır PII** bulunur (kişi adı, e-posta, telefon, TCKN, kullanıcı adı yok). `dogrulanmis_saha_calismalari.csv` yalnızca `search_web` ile doğrudan teyit edilen resmî/akademik/sendika verilerini içerir; teyit edilmeyen hücreler boş veya `—` bırakılmıştır.

## Dosyalar

| Dosya | İçerik | Lisans |
| :--- | :--- | :--- |
| [dogrulanmis_saha_calismalari.csv](./dogrulanmis_saha_calismalari.csv) | Resmî başvuru istatistikleri (ALO 170, KDK, TİHEK, CİMER, TBMM) ve doğrulanmış nicel saha anketlerinin (2009–2026) yapılandırılmış derlemesi | CC BY-SA 4.0 |
| [oruntu_frekans_ve_risk_haritasi.csv](./oruntu_frekans_ve_risk_haritasi.csv) | Genişletilmiş tüm **30 taksonomi kodunu** (`OA-01..08`, `AA-01..08`, `AD-01..07`, `ID-01..07`) gerçek saha sinyal kaynakları, kök neden katmanları, risk düzeyleri ve ilgili çözüm/dilekçe belgeleriyle eşleştiren tablo | CC BY-SA 4.0 |
| [veri_ozetleyici.py](./veri_ozetleyici.py) | CSV veri setlerini okuyup şema/URL/eksik alan doğrulaması yapan ve konsola özet istatistik/kapsama tablosu basan sıfır bağımlılıklı Python 3.10+ CLI aracı | MIT |

## Veri Sözlüğü

### `dogrulanmis_saha_calismalari.csv`
- `kayit_id`: Benzersiz kayıt kimliği (`VS-001`, ...)
- `tur`: `resmi_istatistik` · `sendika_anketi` · `meslek_orgutu_anketi` · `dernek_anketi` · `hakemli_makale`
- `donem`: Yıl veya yıl aralığı (`2011-2025`, `2025`, ...)
- `kurum_yazar`: Resmî kurum, sendika veya yazar künyesi
- `kapsam_ve_hedef`: Kapsanan grup ve metrik başlığı
- `orneklem_veya_hacim`: Örneklem `N` veya başvuru hacmi
- `raporlanan_metrik`: Doğrulanmış oran/sayı/bulgu özeti
- `kaynak_rapor`: Depo içi kaynak raporu göreli yolu
- `url_durumu`: `dogrulandi` veya `ikincil_ozet_veya_eksik`

### `oruntu_frekans_ve_risk_haritasi.csv`
- `kod`: Taksonomi örüntü kodu (`OA-01`..`ID-07`, toplam 30 kod)
- `eksen`: `OA` · `AA` · `AD` · `ID`
- `baslik`: Örüntü başlığı
- `saha_sinyal_kaynaklari`: Bu örüntünün gözlemlendiği doğrulanmış saha kanalları (ör. `ALO170`, `KDK`, `TIHEK`, `Basin/TBMM`, `Forum`, `Sendika/TTB`)
- `risk_seviyesi`: `yuksek` · `kritik` · `orta_yuksek`
- `birincil_kok_neden`: `makro` / `mikro` ana eşleşmesi
- `cozum_dokumani`: İlgili çözüm tasarımı veya rehber dosyası

## Kullanım

Depo kök dizininden:

```bash
python veri-setleri/veri_ozetleyici.py
```

Çıkış kodu `0`, tüm CSV başlık/tutarlılık ve 30 kodluk eksen kapsamı kontrollerinin geçtiğini gösterir.
