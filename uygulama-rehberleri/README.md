# `akademik-ayna` Kurumsal ve Akademik Uygulama Rehberleri

![Mevzuat ve reform mimarisi illüstrasyonu](../gorseller/mevzuat-ve-reform-mimarisi.jpg)

Bu dizin, `akademik-ayna` kapsamındaki analizleri, çözüm tasarımlarını ve hukuki/ölçüm araçlarını **kampüste doğrudan uygulanabilir** adım adım kılavuzlara dönüştürür. Belgeler; üniversite üst yönetimleri, bölüm/enstitü kurulları, bağımsız destek/ombudsmanlık birimleri ve öğrenci toplulukları için sıfır kişisel veri (PII) ve şeffaf kaynak disipliniyle hazırlanmıştır.

> [!NOTE]
> Bu rehberlerdeki tüm şablonlar, bütçe/kaynak kalemleri ve süreç akışları **örnek uygulama modelleri** niteliğindedir; bağlayıcı mevzuat veya hukuki mütalaa yerine geçmez. Kurumsal yürürlük öncesinde ilgili üniversitenin Hukuk Müşavirliği, Senato/Mütevelli Heyeti ve güncel resmî mevzuat üzerinden uyarlama yapılmalıdır.

---

## 1. Uygulama Rehberleri İndeksi (6 Uygulama Kiti)

| # | Rehber | Odak ve Kapsam | Başlıca Hedef Kitle | Doğrudan İlgili Temel Modeller |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [Senato Sunum ve İkna Paketi](./senato-sunum-ve-ikna-paketi.md) | Üniversite Senatosu / Mütevelli Heyeti için 12 slaytlık karar sunumu iskeleti, 5 temel yönetici itirazına kanıta dayalı yanıtlar ve TL tutarı uydurmadan kurgulanan düşük/sıfır maliyetli 1 dönemlik pilot kaynak modeli | Rektörlük, Senato, Mütevelli Heyeti, Genel Sekreterlik | [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md), [ornek-universite-yonergesi.md](../araclar-ve-sablonlar/ornek-universite-yonergesi.md), [resmi-sikayet-istatistikleri.md](../saha-istihbarati/resmi-sikayet-istatistikleri.md) |
| 2 | [Bölüm ve Enstitü Pilot Uygulama Kılavuzu](./bolum-ve-enstitu-pilot-uygulama-kilavuzu.md) | Bir bölüm veya enstitüde 1 akademik dönemlik (14 hafta) uçtan uca pilot takvimi: Hafta 0 hazırlık, rubrik ilanı, danışman–öğrenci mutabakatı, açık arşiv, dönem ortası nabız, `k >= 10` iklim ölçümü (`iklim_analiz.py`), KPI ve risk azaltma tablosu | Bölüm Başkanları, Enstitü Müdürleri, Anabilim Dalı Kurulları, Fakülte Kalite Komisyonları | [seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md), [danisman-ogrenci-mutabakat-metni.md](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md), [acik-kaynak-arsiv-protokolu.md](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md), [kampus-iklim-anketi.md](../araclar-ve-sablonlar/kampus-iklim-anketi.md) |
| 3 | [Öğrenci Kulübü Kurulum Kiti](./ogrenci-kulubu-kurulum-kiti.md) | Akran dayanışması, eşit erişimli açık arşiv, kapsayıcı davranış kuralları ve güvenli devir-teslim odaklı öğrenci topluluğu/kulübü kurulum ve işletim rehberi | Öğrenci Kulüpleri, Proje Takımları, Bölüm Temsilcileri | [acik-kaynak-arsiv-protokolu.md](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md), [kampus-iklim-anketi.md](../araclar-ve-sablonlar/kampus-iklim-anketi.md) |
| 4 | [Kriz ve Başvuru Akışı Protokolü](./kriz-ve-basvuru-akisi-protokolu.md) | İlk temastan resmî yönlendirme, geçici koruma tedbirleri ve 60./180. gün misilleme kontrol takibine kadar kriz yönetimi ve başvuru yönlendirme akışı | Ombudsmanlık/Destek Birimleri, İlk Temas Noktaları, Rehberlik ve Hukuk Ekipleri | [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md), [ornek-universite-yonergesi.md](../araclar-ve-sablonlar/ornek-universite-yonergesi.md) |
| 5 | [Yıllık Şeffaflık Raporu Hazırlama Kılavuzu](./yillik-seffaflik-raporu-hazirlama-kilavuzu.md) | PII arındırma, `k >= 10` ve ikincil bastırma (`SUPPRESSED_K10` / `SUPPRESSED_SECONDARY`), `seffaflik_raporu_sema.json` üretimi, otomatik doğrulama (`exit code = 0`), Senato onay rubriği/RACI ve kamuoyu duyuru şablonunu içeren 6 aşamalı SOP | Ombudsmanlık Ofisleri, Eşitlik Birimleri, Kurumsal Kalite Komisyonları | [acik-veri-ve-hesaplayicilar/README.md](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md), [olcum-metodolojisi-ve-acik-veri-standardi.md](../arastirmalar/olcum-metodolojisi-ve-acik-veri-standardi.md), [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md) |
| 6 | [Etik Araştırma Ekibi ve Laboratuvar Kurulum Kiti](./etik-arastirma-ekibi-ve-laboratuvar-kurulum-kiti.md) | Araştırma ekipleri ve laboratuvarlar için 1. gün uyum paketi: CRediT/ICMJE başlangıç matrisi, AAMC mutabakatı, ortak Git/OSF erişim sözleşmesi, bağlantıyı kesme sınırı ve misillemesiz rotasyon kontrol listesi | Lab Yürütücüleri (PI), Proje Koordinatörleri, Lisansüstü Öğrenciler ve Bursiyerler | [protokol_uretici.py](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py), [docs/protokol-studyosu.html](../docs/protokol-studyosu.html), [proje-yazarlik-ve-katki-protokolu.md](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) |

---

## 2. Aktör Bazlı "Nereden Başlamalı?" Haritası

| Aktör / Rol | İlk Okunacak Rehber | İlk 30 Günlük Somut Başlangıç Adımı | Tamamlayıcı Çekirdek Araçlar |
| :--- | :--- | :--- | :--- |
| **Öğrenci Kulübü** | [ogrenci-kulubu-kurulum-kiti.md](./ogrenci-kulubu-kurulum-kiti.md) | Telif ve PII içermeyen dönemlik ders/oryantasyon açık arşivini başlatın; görev dağılımı ve kapalı grup dışı duyuru kuralını yazılılaştırın. | [acik-kaynak-arsiv-protokolu.md](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md), [kampus-iklim-anketi.md](../araclar-ve-sablonlar/kampus-iklim-anketi.md) |
| **Bölüm Başkanı / Enstitü Müdürü** | [bolum-ve-enstitu-pilot-uygulama-kilavuzu.md](./bolum-ve-enstitu-pilot-uygulama-kilavuzu.md) | 14 haftalık pilot kapsamına 3–5 ders (rubrik ilanı) ve gönüllü lisansüstü gruplarını (mutabakat metni) dâhil edin; dönem sonu `k >= 10` iklim ölçüm takvimini sabitleyin. | [seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md), [danisman-ogrenci-mutabakat-metni.md](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md), [es-danismanlik-ve-degisiklik-protokolu.md](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) |
| **Rektörlük / Senato / Mütevelli Heyeti** | [senato-sunum-ve-ikna-paketi.md](./senato-sunum-ve-ikna-paketi.md) | 12 slaytlık karar sunumuyla **1 dönemlik düşük/sıfır maliyetli pilot** onayını alın; yönerge taslağını Hukuk Müşavirliği incelemesine ve 2025/3 uyum kontrolüne sevk edin. | [ornek-universite-yonergesi.md](../araclar-ve-sablonlar/ornek-universite-yonergesi.md), [turkiye-universite-politika-ve-birimleri.md](../arastirmalar/turkiye-universite-politika-ve-birimleri.md), [resmi-sikayet-istatistikleri.md](../saha-istihbarati/resmi-sikayet-istatistikleri.md) |
| **Ombudsman / Destek Birimi** | [kriz-ve-basvuru-akisi-protokolu.md](./kriz-ve-basvuru-akisi-protokolu.md) | Önleyici (gayriresmî) kanal ile resmî yönlendirme kanalını birbirinden ayırın; SLA sürelerini, `k >= 10` anonim raporlama şemasını ve 60./180. gün takip düzenini devreye alın; yıl sonunda [yillik-seffaflik-raporu-hazirlama-kilavuzu.md](./yillik-seffaflik-raporu-hazirlama-kilavuzu.md) SOP'unu işletin. | [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md), [acik-veri-ve-hesaplayicilar/README.md](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md) |

---

## 3. Uygulama İlkeleri ve Çapraz Standartlar

Tüm rehberler aşağıdaki dört ortak güvence üzerine kuruludur:

1. **PII Sıfır ve `k >= 10` Anonimlik:** Pilot ölçümlerde, açık arşivlerde ve şeffaflık raporlarında ad-soyad, e-posta, öğrenci/sicil numarası veya tekilleştirici demografik kesişimler toplanmaz. Yanıt sayısı `n < 10` olan alt birimler [iklim_analiz.py](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md) standardına göre birincil (`SUPPRESSED_K10`) ve gerektiğinde ikincil (`SUPPRESSED_SECONDARY`) bastırmaya alınır.
2. **Önleyici ve Resmî Kanal Ayrımı:** Gizli ilk temas, psikososyal destek ve gönüllü arabuluculuk alanları; disiplin ve hukuki soruşturma mercilerinden yapısal olarak ayrılır. Bu ayrım hem başvuru güvenini korur hem de masumiyet karinesini ve adil savunma hakkını güvenceye alır.
3. **Kişi Değil Süreç Odaklılık:** Uygulama kitleri bireysel hedef göstermeyi değil; şeffaf rubrik, yazılı mutabakat, sürtünmesiz danışman değişikliği ve eşit erişimli arşiv gibi **yapısal önlemleri** merkeze alır.
4. **Küçükten Başla, Ölçerek Büyüt:** Kurum genelinde ani ve ağır maliyetli bir yeniden yapılanma yerine; tek bir bölüm veya enstitüde **1 dönemlik (14 hafta)** ölçülebilir pilotla başlayıp elde edilen anonim metriklerle Senato ölçeğine geçilmesi önerilir.
