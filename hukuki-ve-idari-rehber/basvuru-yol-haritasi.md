# Kademeli Başvuru Yol Haritası

![Dört teraslı hukuki başvuru yol haritası illüstrasyonu](../gorseller/hukuki-yol-haritasi.jpg)

> **Uyarı:** Bu belge genel bir süreç rehberidir ve hukuki danışmanlık yerine geçmez. Uygulanabilir mevzuat, yetkili merci ve yasal başvuru süreleri kişinin statüsüne (lisans/lisansüstü öğrenci, devlet veya vakıf üniversitesi çalışanı, bursiyer vb.) ve olayın niteliğine göre değişiklik gösterebilir; resmi adım atmadan önce güncel mevzuat (`mevzuat.gov.tr`) ve gerekiyorsa bir avukat görüşüyle teyit edilmelidir.

## Süreç Akış Şeması

```mermaid
flowchart TD
    S["Olay Örüntüsünün Fark Edilmesi"] --> A1["Aşama 1: Belgeleme ve Statü Netleştirme"]
    A1 --> D{"Kişinin Statüsü ve Kurum Türü"}
    D -->|"Öğrenci"| B1["Bölüm / Dekanlık / Enstitü / Öğrenci İşleri"]
    D -->|"Devlet Üni. Personeli"| B2["Rektörlük / Etik / Psikolojik Taciz Birimi (2547 & 657)"]
    D -->|"Vakıf Üni. Çalışanı"| B3["Kurum Yönetimi / İK (4857 & TBK m. 417)"]

    B1 --> C{"Sonuç Alındı mı? / Çıkar Çatışması Var mı?"}
    B2 --> C
    B3 --> C

    C -->|"Evet"| END["İzleme ve Süreç Kapanışı"]
    C -->|"Hayır / Çıkar Çatışması"| E["Aşama 3: Üst Kurul ve Bağımsız Denetim"]
    E --> E1["YÖK / CİMER / ALO 170"]
    E --> E2["KDK (Kamu İdareleri İçin) / TİHEK (Ayrımcılık Temelli)"]
    E1 --> F["Aşama 4: Yargı Yolları (İdari / İş / Hukuk / Ceza)"]
    E2 --> F
```

## Aşama 1: Durumu Belgeleme ve Statüyü Netleştirme

1. **Kendi statünüzü ve karşı tarafın statüsünü belirleyin:** Devlet üniversitesi mi vakıf üniversitesi mi? Öğrenci, memur/akademik personel, bursiyer ya da iş sözleşmeli çalışan mı? (Bu ayrım hangi kanunun ve başvuru merciinin öne çıkacağını belirler; bkz. [Statüye Göre Mevzuat Özeti](./mevzuat-ozeti.md).)
2. **Süreç kaydı oluşturun:** Olayları kronolojik, somut ve yorumdan arındırılmış biçimde kendi özel cihazınızda [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) ile kaydedin.
3. **Yazılı iletişim çizgisini koruyun:** Kritik talepleri, revizyon isteklerini ve itirazları mümkün olduğunca resmi e-posta veya kurumsal bilgi sistemleri üzerinden yürütün. (Kişisel ses/görüntü kayıtlarının hukuka uygunluk sınırları için mutlaka [Delil ve KVKK Rehberi](./delil-ve-kvkk-rehberi.md) belgesini inceleyin.)

## Aşama 2: Kurum İçi Başvuru Kanalları

- İlgili duruma göre Bölüm Başkanlığı, Dekanlık, Enstitü Müdürlüğü veya Rektörlüğe **yazılı ve evrak kayıt numaralı (EBYS)** ya da resmî elektronik başvuru sistemi üzerinden takip numaralı dilekçe ile başvurun ([Dilekçe İskeletleri](../araclar-ve-sablonlar/dilekce-iskeletleri.md)).
- Üniversite bünyesinde mevcutsa: Psikolojik Tacizle Mücadele Birimi, Etik Kurul, Öğrenci Dekanlığı veya Ombudsmanlık/Arabuluculuk ofisi.
- Devlet üniversitelerinde kamu görevlisi statüsündeki personel için 657 sayılı Kanun m. 21 kapsamında amirlere müracaat ve şikâyet hakkı kullanılabilir.
- İdari işlemlere (ör. sınav/itiraz sonucu, danışman değişikliği talebi) karşı ilgili yönetmeliklerde tanımlı kısa itiraz sürelerine dikkat edilmelidir.

## Aşama 3: Üst Kurul ve Bağımsız Denetim Kanalları

Kurum içi başvurudan sonuç alınamadığında, cevapsız bırakıldığında veya çıkar çatışması şüphesi bulunduğunda statüye göre değerlendirilebilecek kanallar:

- **Yükseköğretim Kurulu (YÖK):** Yükseköğretim kurumlarına yönelik idari/denetim başvuruları.
- **CİMER:** Resmî kayıt ve ilgili kuruma yönlendirme kanalı.
- **ALO 170 (Çalışma ve Sosyal Güvenlik İletişim Merkezi):** İşyerinde psikolojik taciz (mobbing) konusunda rehberlik ve destek kaydı (`2025/3` sayılı Cumhurbaşkanlığı Genelgesi kapsamında).
- **TBMM Dilekçe Komisyonu:** Genel nitelikli hak arama ve idari şikâyet başvuruları.
- **Kamu Denetçiliği Kurumu (KDK / Ombudsmanlık):** Kamu idaresi niteliğindeki devlet üniversitelerinin işlem, eylem ve ihmallerine karşı (kurum içi yollar tüketildikten sonra) ücretsiz başvuru ve tavsiye kararı kanalı (`6328` sayılı Kanun).
- **Türkiye İnsan Hakları ve Eşitlik Kurumu (TİHEK):** Cinsiyet, ırk, renk, dil, din, inanç, mezhep, felsefi ve siyasi görüş, etnik köken, servet, doğum, medeni hâl, sağlık durumu, engellilik veya yaş gibi ayrımcılık temellerine dayanan "işyerinde yıldırma" vakaları için (`6701` sayılı Kanun).

## Aşama 4: Yargı Yolları

İdari işlemin iptali, tazminat, iş hukuku talepleri veya suç teşkil edebilecek fiiller söz konusu olduğunda ilgili yargı mercileri devreye girer:

- **İdari Yargı (İdare Mahkemesi):** Devlet üniversitelerinde hukuka aykırı idari işlemlerin iptali ve tam yargı (tazminat) davaları (Anayasa m. 129 gereği kamu görevlilerinin görevleriyle bağlantılı işlemlerinde dava idareye yöneltilir).
- **İş / Hukuk Mahkemeleri:** Vakıf üniversitesi çalışanlarının iş sözleşmesi ve TBK m. 417 kapsamındaki hak/tazminat talepleri (dava şartı arabuluculuk dâhil).
- **Cumhuriyet Başsavcılığı:** Somut fiile göre TCK kapsamında suç şüphesi taşıyan durumlar (hakaret, tehdit, şantaj, eziyet, eğitim ve öğretim hakkının engellenmesi vb.).

Bu aşamada hak ve süre kaybı yaşanmaması için bir avukattan destek alınması tavsiye edilir.

## Başvuruların En Sık Reddedilme Nedenleri (Saha Otopsisi Özeti)

Ayrıntılı inceleme için [Başvuru Başarı ve Başarısızlık Otopsisi](../saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md) raporuna bakın:

- **Usul hataları:** EBYS kayıt numarası almamak, `İYUK` / `2547 m. 53/C` / `KDK` / `AYM` sürelerini kaçırmak, KDK ve TİHEK'te zorunlu ön başvuruyu tüketmemek, vakıf üniversitesinde yanlış yargı koluna başvurmak (**akademik personel → İdare Mahkemesi**, **idari/destek personel → İş Mahkemesi**) ve TİHEK başvurularında `6701` kapsamındaki ayrımcılık temelini belirtmemek.
- **Esas ve delil hataları:** Süreklilik göstermeyen tekil olayı mobbing olarak sunmak, kronolojik olay günlüğü ve e-posta/sağlık belgesi olmadan soyut iddia ile yetinmek, seri hukuka aykırı işlemleri zamanında iptal davasına taşımamak ve gizli/izinsiz ses veya görüntü kaydına güvenmek (`TCK m. 132–134` riski).

## Başvuru Öncesi Hızlı Kontrol

- [ ] Tüm iddialar tarih, yer, kişi rolü ve varsa resmi belge/e-posta izleriyle desteklendi mi?
- [ ] Talep net ve ölçülebilir yazıldı mı? (Örn. "sınav kâğıdının yeniden incelenmesi", "danışman değişikliğinin onaylanması", "idari inceleme başlatılması")
- [ ] Dilekçe kopyası ve evrak kayıt numarası (EBYS) güvenli biçimde saklandı mı?
- [ ] Yasal itiraz/başvuru ve zamanaşımı süreleri güncel mevzuattan kontrol edildi mi?
