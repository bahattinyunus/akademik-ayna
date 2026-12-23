# Doğrulanmış Açık Veri Setleri (`veri-setleri/`)

Bu dizin, `akademik-ayna v5.0` **Açık Veri Gözlemevi** için hem **canlı açık bilim API'lerinden** (OpenAlex ve Europe PMC / PubMed) çekilen hem de depo içi doğrulanmış raporlardan yapılandırılan **8 CSV veri seti (680 satır)**, üstveri JSON dosyası ve sıfır bağımlılıklı iki Python CLI aracını barındırır.

> **Gizlilik ve Doğruluk Garantisi:** Tüm satırlarda **sıfır PII** bulunur (kişi adı, e-posta, telefon, TCKN, kullanıcı adı yok). Toplu CSV dosyalarında ham `https://` URL yerine normalize kimlikler (`openalex_id`, `doi`, `ror_id`, `pmid`, `alan_adi`) tutulur. Biyolojik/hayvan davranışı anlamındaki *"mobbing"* gürültüsü otomatik süzgeçle elenmiştir.

## Dosyalar ve Araçlar

| Dosya | Satır | İçerik ve Kaynak | Lisans |
| :--- | :---: | :--- | :--- |
| [akademik_literatur_openalex.csv](./akademik_literatur_openalex.csv) | **191** | OpenAlex Works API'den çekilmiş, tekilleştirilmiş hakemli makaleler (`140` küresel, `31` Türkiye yükseköğretim, `20` tıp/sağlık asistan; `%80,6` açık erişim) | CC BY-SA 4.0 / CC0 üstveri |
| [literatur_yillik_trend_openalex.csv](./literatur_yillik_trend_openalex.csv) | **27** | OpenAlex `group_by=publication_year` üzerinden `2000–2026` arası 4 yıllık yayın serisi | CC BY-SA 4.0 / CC0 üstveri |
| [pubmed_akademik_mobbing.csv](./pubmed_akademik_mobbing.csv) | **64** | Europe PMC / PubMed REST API biyomedikal, tıp asistanlığı ve hemşirelik literatürü (`31` TR, `33` küresel) | CC BY-SA 4.0 / CC0 üstveri |
| [turkiye_universiteleri_acik_envanter.csv](./turkiye_universiteleri_acik_envanter.csv) | **242** | OpenAlex Institutions API (ROR) Türkiye yükseköğretim envanteri + **29 doğrulanmış `.edu.tr` politika profili** (`1 S4`, `17 S3`, `11 S2`) | CC BY-SA 4.0 / CC0 üstveri |
| [yargi_ictihat_veritabani.csv](./yargi_ictihat_veritabani.csv) | **35** | AYM (`5`), Danıştay/İDDK (`5`), Yargıtay (`8`), Uyuşmazlık (`4`), KDK (`5`) ve TİHEK (`8`) karar/dosya kaydı | CC BY-SA 4.0 |
| [resmi_sikayet_zaman_serisi.csv](./resmi_sikayet_zaman_serisi.csv) | **47** | ALO 170, KDK, TİHEK, CİMER, TBMM, YÖK (`2025–2026`) ve TÜİK beyin göçü zaman serileri | CC BY-SA 4.0 |
| [dogrulanmis_saha_calismalari.csv](./dogrulanmis_saha_calismalari.csv) | **44** | Resmî başvuru istatistikleri ve doğrulanmış nicel/nitel saha çalışmaları (`VS-001`–`VS-044`) | CC BY-SA 4.0 |
| [oruntu_frekans_ve_risk_haritasi.csv](./oruntu_frekans_ve_risk_haritasi.csv) | **30** | Tüm 30 taksonomi kodu (`OA-01..08`, `AA-01..08`, `AD-01..07`, `ID-01..07`) için risk/kök neden/çözüm eşleştirmesi | CC BY-SA 4.0 |
| [veri_cekme_ozeti.json](./veri_cekme_ozeti.json) | — | Son canlı API çekim tarihi (`2026-12-23`), kaynak API'ler, satır sayıları ve filtre özeti | CC BY-SA 4.0 |
| [acik_veri_cekici.py](./acik_veri_cekici.py) | — | Sıfır bağımlılıklı OpenAlex + Europe PMC canlı veri çekici CLI (PII maskeleme + biyolojik gürültü filtresi) | MIT |
| [veri_ozetleyici.py](./veri_ozetleyici.py) | — | 8 CSV + üstveri JSON şema/benzersizlik/referans doğrulayıcısı ve `--json` özetleyici CLI | MIT |

## Temel Veri Sözlüğü

- **`akademik_literatur_openalex.csv`:** `openalex_id, doi, yil, baslik, dergi_veya_kaynak, tur, dil, acik_erisim, atif_sayisi, ulke_kodlari, birincil_konu, kategori`
- **`literatur_yillik_trend_openalex.csv`:** `yil, kuresel_akademik_mobbing, turkiye_mobbing_genel, turkiye_akademik_mobbing, tip_egitimi_zorbalik`
- **`pubmed_akademik_mobbing.csv`:** `pmid, pmcid, doi, yil, baslik, dergi, acik_erisim, atif_sayisi, kapsam`
- **`turkiye_universiteleri_acik_envanter.csv`:** `openalex_kurum_id, ror_id, kurum_adi, sehir, kurum_turu, alan_adi, yayin_sayisi, atif_sayisi, politika_duzeyi, politika_birim_adi, denetim_durumu`
- **`yargi_ictihat_veritabani.csv`:** `karar_id, merci_grubu, merci, esas_veya_basvuru_no, karar_no, karar_tarihi, yil, sektor_veya_baglam, sonuc_kategorisi, sonuc_ozeti, temel_ilke, ilgili_mevzuat, kaynak_rapor`
- **`resmi_sikayet_zaman_serisi.csv`:** `seri_id, kurum, metrik_kodu, donem, yil, deger, birim, aciklama, kaynak_rapor`
- **`dogrulanmis_saha_calismalari.csv`:** `kayit_id, tur, donem, kurum_yazar, kapsam_ve_hedef, orneklem_veya_hacim, raporlanan_metrik, kaynak_rapor, url_durumu`
- **`oruntu_frekans_ve_risk_haritasi.csv`:** `kod, eksen, baslik, saha_sinyal_kaynaklari, risk_seviyesi, birincil_kok_neden, cozum_dokumani`

## Kullanım

Depo kök dizininden:

```bash
# Tüm 8 CSV veri setini ve referansları doğrula (ağsız)
python veri-setleri/veri_ozetleyici.py
python veri-setleri/veri_ozetleyici.py --json

# Canlı API verilerini yeniden çek (ağ erişimi gerekir)
python veri-setleri/acik_veri_cekici.py --target all
python veri-setleri/acik_veri_cekici.py --target openalex_trends --dry-run
```

Çıkış kodu `0`, tüm şema/benzersizlik/referans ve sayı aralığı kontrollerinin `0` hatayla geçtiğini gösterir.
