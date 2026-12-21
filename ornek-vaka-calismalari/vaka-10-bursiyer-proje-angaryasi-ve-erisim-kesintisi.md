# Vaka 10: Proje Bursiyerinde Angarya, Erişim Kesintisi ve Veri Kilitleme (`OA-03` / `OA-05` / `ID-01` / `OA-06`)

> **1. Hukuki Bilgilendirme Uyarısı:** Bu vaka çalışması **tamamen kurgusal ve anonimdir**; hiçbir gerçek proje bursiyerini, yürütücüyü, laboratuvarı, TÜBİTAK/BAP projesini veya üniversiteyi temsil etmez. Yalnızca eğitim ve süreç farkındalığı amacıyla hazırlanmıştır; **hukuki danışmanlık yerine geçmez**. Burs sözleşmesi feshi, sosyal güvenlik ve görevli yargı kolu somut projeye göre değişebileceğinden işlem öncesinde ilgili fon mevzuatını ve [mevzuat.gov.tr](https://www.mevzuat.gov.tr) metinlerini kontrol edin ve avukat görüşü alın.

---

## 2. Kurgusal Özet ve Zaman Çizelgesi

**Statü ve kurum:** Bir devlet üniversitesinde yürütülen TÜBİTAK/BAP destekli projede `5510` s.K. `m. 5/b` kapsamında görev alan lisansüstü **proje bursiyeri** (`Bursiyer J`).

`Bursiyer J`, proje iş paketleri kapsamında veri toplama, analiz kodu geliştirme ve deney raporlamasını büyük ölçüde üstlenmiştir. Ancak proje başında yazılı bir **CRediT/ICMJE katkı protokolü** imzalanmamıştır. İlerleyen aylarda proje yürütücüsü, sözleşmede yer almayan kişisel işlerini (farklı bir özel danışmanlık dosyasının çevirisi, bölüm dışı evrak ve mesai dışı sürekli raporlama) bursiyere yüklemeye başlamıştır. `Bursiyer J`, kapsam dışındaki işleri nazikçe netleştirmek isteyince yürütücü sözlü olarak *"bursunu yenilemem"* demiş; bir hafta içinde proje **Git deposu, ham veri klasörü ve laboratuvar erişimi** gerekçesiz kapatılmış ve üretilen analiz kodlarının yürütücünün yeni taslak makalesinde bursiyer adı olmadan kullanıldığı fark edilmiştir.

| Tarih (Kurgusal) | Olay Özeti (Yorumsuz) | Kanal / Kayıt Durumu |
| :--- | :--- | :--- |
| `02.03.2026` | Proje bursiyerlik sözleşmesi başladı (`5510` m. 5/b sigorta bildirimi yapıldı); yazılı yazarlık/veri devir protokolü yapılmadı. | Proje dosyası / sözleşme |
| `10.03–28.08.2026` | `Bursiyer J`, veri temizleme, analiz kodu ve ara rapor şekillerini üretti; ortak Git deposunda zaman damgalı kayıt oluştu. | Git commit + e-posta eki |
| `04.09.2026` | Yürütücü, proje iş paketi dışındaki özel bir metnin hafta sonuna kadar çevrilmesini talep etti (`OA-03`). | Anlık mesaj / sözlü |
| `08.09.2026` | `Bursiyer J`, **İletişim Şablonu #3** uyarlamasıyla iş paketi kapsamı netleştirmesi istedi; yürütücü sözlü olarak *"bursun tek imzama bağlı"* yanıtını verdi (`ID-01`, `OA-05`). | Laboratuvar görüşmesi (tanık rolü: 1 lisansüstü öğrenci) |
| `15.09.2026` | Ortak Git deposu, ham veri klasörü ve laboratuvar kart erişimi yazılı gerekçe olmadan kapatıldı; taslakta bursiyer adının yer almadığı anlaşıldı (`OA-06`). | Erişim hatası ekran kaydı |
| `18.09.2026` | `Bursiyer J`, **Dilekçe İskeleti 3** (kurum içi inceleme) ve **Dilekçe İskeleti 7** (`2547` m. `53/A` etik ön inceleme) başvurularını hazırlayıp EBYS ile teslim etti. | EBYS (evrak kayıt numaralı) |

---

## 3. Örüntü Kodları ve Kök Nedenler

- **`OA-03` — Kapsam Dışı Angarya:** Proje iş paketleriyle ilgisiz özel/idari işlerin burs yenileme beklentisi üzerinden bursiyere yüklenmesi (bkz. [ogrenci-akademisyen.md](../vaka-taksonomisi/ogrenci-akademisyen.md)).
- **`OA-05` — Burs, Laboratuvar ve Referans Baskısı:** Laboratuvar, ham veri ve Git erişiminin akademik/sözleşmesel ölçütler yerine tek yürütücüye itaate bağlanması.
- **`ID-01` — Geçici ve Sözleşmeli Statü Kırılganlığı:** `6676` sayılı Kanun (`1 Mart 2016`) ile `5510` s.K. `m. 5/b` kapsamına alınan bursiyerlerin yalnızca kısa vadeli sigorta kollarından yararlanıp `4857` İş Kanunu ve `657` memuriyet güvenceleri dışında kalması (bkz. [idari-surecler.md](../vaka-taksonomisi/idari-surecler.md) ve [idari-personel-ve-kirilgan-gruplar-raporu.md](../saha-istihbarati/idari-personel-ve-kirilgan-gruplar-raporu.md)).
- **`OA-06` — Öğrenci Emeğinin Haksız Sahiplenilmesi:** Git/ham veri erişimi kesilerek bursiyerin ürettiği kod ve analiz katkısının yazarlık listesi dışında bırakılması.
- **Kök neden bağlantıları:**
  - *Makro:* [Tekelci bağımlılık ve güvencesizlik](../kok-neden-analizi/makro-yapisal-faktorler.md) (burs onayı, cihaz erişimi ve veri deposunun tek kişide toplanması; bkz. [disiplin-bazli-risk-analizleri.md](../arastirmalar/disiplin-bazli-risk-analizleri.md)).
  - *Mikro:* [Bilgi asimetrisi ve örtük saldırganlık](../kok-neden-analizi/mikro-davranissal-faktorler.md) (bursiyerin yasal statüsündeki gri alanın baskı aracına dönüştürülmesi).

---

## 4. Adım Adım Ne Yapılmalı?

### Adım 1: Olay Günlüğü ve Katkı/Erişim Kanıtı Oluşturun
Özel cihazınızda [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) ile kayıt tutun. **Gizli proje verilerini veya üçüncü kişi bilgilerini açık ağa yüklemeyin:**

```text
Kayıt No: 010 (kurgusal/anonim örnek)
Tarih ve Saat: 15.09.2026 / 10:05
Konum / Kanal: Ortak Git deposu + laboratuvar kart okuyucu
Bağlam: 08.09.2026 tarihli iş paketi kapsam netleştirme e-postasından 7 gün sonra
Somut Gözlem: Proje deposuna girişte erişim yetkimin kaldırıldığı görüldü;
aynı gün laboratuvar kartım kapıyı açmadı. Önceden gönderilmiş yazılı bir
fesih, güvenlik ihlali veya gerekçe bildirimi bulunmamaktadır.
Kanıt İzi: 02.03.2026 burs sözleşmesi; 10.03–28.08.2026 Git commit hash
özetleri ve ara rapor e-postaları (CRediT: R02 Data curation, R03 Formal
analysis, R09 Software); 08.09.2026 kapsam e-postası; erişim hatası kaydı.
Etki ve Tekrar: Proje görevini sürdürme ve katkı kanıtına erişim engellendi
(OA-03/OA-05/ID-01/OA-06).
```

### Adım 2: Erişim Kesintisi, Burs Statüsü ve CRediT Netleştirme E-postası
[Pratik İletişim Şablonları #3, #8 ve #10](../araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md) birleşimiyle yürütücüye ve gerekirse proje birimine (BAP/TTO) ölçülü e-posta gönderin:

```text
Kime: ad.soyad@ornek.edu.tr (Proje Yürütücüsü)
Bilgi: ad.soyad@ornek.edu.tr (İlgili BAP / Proje Yönetim Birimi — gerekliyse)
Konu: [Proje No] — Erişim Kısıtlaması, İş Paketi Kapsamı ve Katkı/Veri Kayıtları Teyidi

Sayın [Unvan],

08.09.2026 tarihli kapsam netleştirme mesajımın ardından, 15.09.2026 itibarıyla
[Proje No] kapsamındaki ortak Git deposuna, ham verilere ve laboratuvara
erişimimin kapatıldığını fark ettim. Tarafıma önceden iletilmiş yazılı bir
gerekçe veya burs sonlandırma bildirimi bulunmamaktadır.

Sürecin şeffaf biçimde ilerleyebilmesi adına;
1. Erişim kısıtlamasının ve varsa burs sürecimle ilgili değerlendirmenin
   yazılı gerekçesini ve ilgili sözleşme/yönerge maddesini,
2. 10.03–28.08.2026 dönemindeki veri kürasyonu (R02), analiz (R03) ve yazılım
   (R09) katkılarımın zaman damgalı kayıtlarının korunmasını ve proje
   çıktılarında ICMJE/CRediT ölçütlerinin gözetilmesini,
3. Tarafıma ait tez/yayın kısımlarının devrine ilişkin yazılı tutanak
   oluşturulmasını

rica ederim. Ayrıca ilgili dilekçelerimi EBYS üzerinden iletmiş bulunuyorum.

Saygılarımla,
[Bursiyer Ad Soyad]
ad.soyad@ornek.edu.tr
```

### Adım 3: Dilekçeler (3 / 4 / 7) ve Doğru Merciler
- **Kurum içi inceleme ve misilleme koruması:** [Dilekçe İskeleti 3](../araclar-ve-sablonlar/dilekce-iskeletleri.md) (EBYS kayıt numaralı; Rektörlük / Psikolojik Tacizle Mücadele Birimi / BAP Koordinasyon Birimi).
- **Bilimsel araştırma ve yayın etiği (`2547` m. `53/A`):** [Dilekçe İskeleti 7](../araclar-ve-sablonlar/dilekce-iskeletleri.md) — **Bilimsel Araştırma ve Yayın Etiği Kurulu** tarafından ön inceleme zorunludur; ham veri ve sürüm geçmişinin delil olarak korunması ayrıca talep edilir.
- **Evrak akıbeti ve burs/erişim bilgisi (`4982`):** Yanıtsızlık veya sözlü oyalama hâlinde [Dilekçe İskeleti 4](../araclar-ve-sablonlar/dilekce-iskeletleri.md) ile kayıt numarası ve alınan karar sorulur.
- **Üst ve fon mercileri:** Fon sağlayıcı kurumun (TÜBİTAK/BAP) bursiyer/etik bildirim kanalları, YÖK/CİMER ([Dilekçe İskeleti 8](../araclar-ve-sablonlar/dilekce-iskeletleri.md)) ve devlet üniversitesi için **KDK (`6328`)** ([Dilekçe İskeleti 5](../araclar-ve-sablonlar/dilekce-iskeletleri.md)).
- **Yargı kolu notu:** `5510` m. 5/b bursiyeri ne klasik `657` memur ne `4857` işçidir; burs kesintisi veya sözleşme kaynaklı davalarda görevli mahkeme (idari vs. adli yargı) **proje sözleşmesi ve kurum niteliğine göre** avukatla belirlenmelidir.

---

## 5. Kritik Süreler Tablosu

| Süre / Eşik | Tür | Dayanak / Kaynak | Uygulama Notu |
| :--- | :--- | :--- | :--- |
| **10 iş günü** *(Kademe 1 CRediT müzakere / gönderim öncesi gözden geçirme)* | Örnek protokol hedefi | [Proje Yazarlık Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) | Yasal hak düşürücü süre değildir; uyuşmazlıkta gönderimin durdurulması önerilir. |
| **1 ay** *(uyarma/kınama/kesme/kademe)* · **6 ay** *(meslekten/kamu görevinden çıkarma)* | Yasal süre | `2547` sayılı Kanun `m. 53/C` | Disiplin soruşturmasına başlama zamanaşımı; genel zamanaşımı **2 yıl** (meslekten çıkarmada **6 yıl**). *(`m. 53/A` etik kurul ön incelemesi zorunludur.)* |
| **30 gün** *(zımni ret)* / **4 ay** *(azami bekleme)* | Yasal süre | `İYUK` m. 10, 11, 13 (`7331` s.K.) | EBYS kayıtlı idari başvuruların yanıtsız kalması hâlinde (`mevzuat.gov.tr`'den teyit edin). |
| **60 gün** *(iptal davası)* | Yasal süre | `2577` sayılı `İYUK` m. 7 | İdari işlem niteliğindeki ret/fesih/etik kurul kararlarına karşı genel süre. |
| **6 ay** *(KDK başvurusu)* | Yasal süre | `6328` sayılı Kanun m. 17 | Devlet üniversitesinde idari cevabın tebliği veya zımni ret bitiminden itibaren. |
| **Yasal süresi içinde** *(bilgi edinme yanıtı)* | Yasal süre | `4982` sayılı Kanun | Dilekçe İskeleti 4 ile evrak akıbeti sorulur; güncel gün sayısını `mevzuat.gov.tr`'den kontrol edin. |

---

## 6. Sık Yapılan Hatalar (Otopsi Raporuna Bağlı)

1. **Hata #1 — Katkı ve Kapsam Kayıtlarını Tek Kişide Bırakmak:** Tüm kod, ham veri ve deney notlarını yalnızca yürütücünün kontrol ettiği tek bir hesapta tutmak; erişim kesildiğinde `OA-06` ispatını zora sokar.
2. **Hata #4 — Bursiyeri Otomatik `4857` İşçisi Sanarak Yanlış Kanala Gitmek:** `5510` m. 5/b kapsamındaki bursiyerler `4857` iş güvencesi dışında olduğundan dava veya başvuru öncesi statü/sözleşme ayrımı mutlaka doğrulanmalıdır.
3. **Hata #7 — CRediT / ICMJE Kanıtı Yerine Soyut "Emeğimi Çaldılar" İddiası:** Etik kurul (`2547` m. `53/A`) önünde **commit/sürüm zaman damgaları, `R01–R14` rol eşleştirmesi ve yazılı kapsam yazışmaları** belirleyicidir.
4. **Hata #10 — Yayımlanmamış Proje Verisini veya Kişisel Yazışmayı İfşa Etmek:** Kendini savunmak amacıyla gizli proje verilerini veya üçüncü kişi bilgilerini açık Git reposuna/sosyal medyaya yüklemek `KVKK`, telif ve sözleşme ihlali riski doğurur.

---

## 7. Çözüm Tasarımı Bağlantıları

- [Staj ve Laboratuvar Güvenli Çalışma Protokolü](../cozum-tasarimlari/staj-ve-laboratuvar-guvenli-calisma-protokolu.md) (bursiyer görev kapsamı, erişim ve tek kişilik kontrolü önleyen yedekleme)
- [Misilleme Karşıtı İzleme ve Koruma Protokolü](../cozum-tasarimlari/misilleme-karsiti-izleme-ve-koruma-protokolu.md) (burs kesintisi ve erişim kilidine karşı geçici koruma)
- [Proje Yazarlık, Katkı ve Veri Erişim Protokolü (CRediT & ICMJE)](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)
- [Eş-Danışmanlık ve Sürtünmesiz Değişiklik Protokolü](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md)
- [İdari Personel ve Kırılgan Gruplar Raporu](../saha-istihbarati/idari-personel-ve-kirilgan-gruplar-raporu.md) (Bölüm 3.4: TÜBİTAK/BAP proje bursiyerleri)

---

## 8. Eğitim / Atölye İçin 4 Tartışma Sorusu

1. `5510` m. 5/b kapsamındaki proje bursiyerlerinin `4857` İş Kanunu güvenceleri dışında olması, tek yürütücüye bağlı laboratuvarlarda nasıl bir **çıkış maliyeti** doğurur?
2. Erişim kesintisi **yaşanmadan önce** proje deposu ve veri yönetimi nasıl tasarlanmalıydı ki hiçbir tekil rol diğerinin katkı kanıtını silemesin veya kilitleyemesin?
3. `Bursiyer J`'nin hem **Dilekçe 3**, hem **Dilekçe 4 (`4982`)** hem de **Dilekçe 7 (`2547` m. `53/A`)** kanallarını ayrı amaçlarla kullanmasının gerekçesi nedir?
4. Tek başına proje fonu sağlayan veya laboratuvarı yöneten kişi neden **ICMJE 4 ölçütüne** göre otomatik yazarlık hakkına ya da bursiyere kapsam dışı kişisel iş yükleme yetkisine sahip değildir?
