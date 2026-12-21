# Uzaktan Eğitim, Yapay Zekâ ve Dijital Gözetim Kaynaklı Mobbing Araştırma Raporu

![Dijital sınırlar ve yapay zekâ şeffaflığı illüstrasyonu](../gorseller/dijital-sinirlar-ve-yapay-zeka-seffafligi.jpg)

> [!NOTE]
> **Kapsam, Yöntem ve Hukuki Uyarı:** Bu rapor; yükseköğretimde uzaktan/hibrit eğitim, dijital iletişim araçları, çevrim içi sınav gözetimi (*proctoring*) ve üretken yapay zekâ tespit araçları (*AI detectors*) üzerinden ortaya çıkan psikolojik taciz, mahremiyet ihlali ve haksız disiplin/değerlendirme risklerini yalnızca doğrulanmış birincil mevzuat ve uluslararası çerçeveler ışığında inceler. Doğrulanmamış hiçbir istatistik, yüzde, tahmini hata oranı, sahte DOI veya gerçek kişi verisi (PII) içermez. Hukuki açıklamalar genel bilgilendirme amaçlıdır ve avukat değerlendirmesinin yerini tutmaz.

**İlişkili Depo Belgeleri:**
- Vaka taksonomisi: [Öğrenci–Akademisyen (`OA`)](../vaka-taksonomisi/ogrenci-akademisyen.md) · [Akran ve Dijital Zorbalık (`AD`)](../vaka-taksonomisi/akran-ve-dijital-zorbalik.md) · [İdari Süreçler (`ID`)](../vaka-taksonomisi/idari-surecler.md)
- Hukuk ve gizlilik: [Delil ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) · [Statüye Göre Mevzuat Özeti](../hukuki-ve-idari-rehber/mevzuat-ozeti.md) · [Başvuru Yol Haritası](../hukuki-ve-idari-rehber/basvuru-yol-haritasi.md)
- Çözüm ve şablonlar: [Şeffaf Değerlendirme Rubriği](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md) · [Bağımsız Kampüs Ombudsmanlığı Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) · [İletişim ve Sınır Koyma Şablonları](../araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md) · [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) · [Dilekçe İskeletleri](../araclar-ve-sablonlar/dilekce-iskeletleri.md)

---

## 1. Yönetici Özeti ve Taksonomi Eşleştirmesi

Yükseköğretimde dijitalleşme; ders materyallerine erişimi, esnek çalışma düzenini ve uluslararası iş birliğini kolaylaştırmıştır. Buna karşılık **mesai dışı sürekli erişilebilirlik beklentisi**, **orantısız kamera/ekran gözetimi** ve **kanıt değeri tartışmalı yapay zekâ tespit skorlarına dayalı disiplin suçlamaları**, klasik kampüs hiyerarşisini zaman ve mekân sınırlarından koparan yeni psikolojik taciz ve hak ihlali kanalları üretmiştir.

Bu raporun temel çıkarımı üç ilkeye dayanır:
1. **Dijital Sınır Hakkı:** Resmî eğitim ve araştırma iletişimi, belirli saatlere ve kurumsal kanallara bağlanmalıdır; mesai dışı anlık yanıt vermemek değerlendirme, burs veya görevlendirme dezavantajına dönüştürülemez.
2. **Ölçülü Gözetim ve Veri Minimizasyonu:** Çevrim içi ders ve sınavlarda kamera, mikrofon, ekran kaydı veya üçüncü taraf gözetim yazılımlarının kullanımı `6698` sayılı KVKK ile `TCK m. 132–134` sınırları içinde kalmalı; her zaman daha az müdahaleci alternatifler (açık kitap sınavı, aşamalı proje, sözlü değerlendirme) önceliklendirilmelidir.
3. **Olasılıksal Skora Karşı Usul Güvencesi:** Üretken yapay zekâ tespit araçlarının ürettiği yüzdelik/olasılıksal skorlar tek başına disiplin cezası veya not sıfırlama gerekçesi yapılamaz; süreç kanıtları ve `2547` sayılı Kanun `m. 54` kapsamındaki savunma hakkı zorunlu güvencedir.

### 1.1. Depo Vaka Taksonomisi Eşleştirmesi

| Taksonomi Kodu | Eksen / Resmî Başlık | Dijital / Uzaktan Eğitim ve Yapay Zekâ Bağlamındaki Görünümü | Başlıca Önleyici / Çözüm Aracı |
| :--- | :--- | :--- | :--- |
| [`OA-01`](../vaka-taksonomisi/ogrenci-akademisyen.md) | **Keyfi ve Gerekçesiz Notlandırma** | Şeffaf rubrik veya süreç doğrulaması olmadan yalnızca otomatik yapay zekâ tespit skoru gerekçesiyle ödev/sınav notunun düşürülmesi veya sıfırlanması. | [Şeffaf Değerlendirme Rubriği](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md), süreç kanıtı ve gerekçeli yazılı itiraz. |
| [`OA-03`](../vaka-taksonomisi/ogrenci-akademisyen.md) | **Kapsam Dışı Angarya** | Akşam, gece, hafta sonu veya tatil günlerinde kapalı mesajlaşma gruplarından acil olmayan görev/revizyon talebi iletilmesi ve "her an çevrim içi olma" baskısı. | Bölüm/lab iletişim saatleri standardı, [İletişim ve Sınır Koyma Şablonları](../araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md). |
| [`OA-04`](../vaka-taksonomisi/ogrenci-akademisyen.md) | **Kamusal Aşağılama ve Hedef Alma** | Çevrim içi ders kayıtlarında veya canlı oturumlarda kamerası kapalı öğrencinin azarlanması; doğrulanmamış kopya/yapay zekâ ithamlarının sınıf önünde dillendirilmesi. | Canlı/kayıtlı oturum davranış standardı, [Ombudsmanlık Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md). |
| [`AD-04`](../vaka-taksonomisi/akran-ve-dijital-zorbalik.md) | **Kapalı Mesajlaşma Gruplarında Dışlama ve Hedef Gösterme** | Resmî duyuru, ders bağlantısı veya proje kararlarının LMS/e-posta yerine gayriresmî sohbet gruplarında döndürülerek belirli öğrencilerin dışlanması ve hedef alınması. | Resmî iletişim kanalının zorunlu kılınması, [Topluluk Davranış Kuralları](../cozum-tasarimlari/topluluk-davranis-kurallari.md). |
| [`AD-05`](../vaka-taksonomisi/akran-ve-dijital-zorbalik.md) | **Çevrim İçi İfşa ve Linç Sarmalı** | Çevrim içi ders ekran görüntülerinin, sınav anı kayıtlarının veya doğrulanmamış kopya/yapay zekâ suçlamalarının sosyal medya ve anonim itiraf sayfalarında yayılması. | `KVKK` ve `TCK` farkındalığı, [Delil ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md), platform uyar-kaldır yolları. |
| [`ID-01`](../vaka-taksonomisi/idari-surecler.md) | **Geçici ve Sözleşmeli Statü Kırılganlığı** | Uzaktan/hibrit çalışan bursiyer, asistan ve sözleşmeli personelin mesai dışı erişilebilirlik baskısına veya dijital performans gözetimine güvencesiz statü nedeniyle itiraz edememesi. | Yazılı çalışma saatleri, nesnel çıktı ölçütleri ve [Bağımsız Ombudsmanlık](../cozum-tasarimlari/ombudsmanlik-modeli.md). |
| [`ID-04`](../vaka-taksonomisi/idari-surecler.md) | **Başvuruların Cevapsız Bırakılması** | Haksız yapay zekâ/intihal ithamı, sınav gözetim arızası veya veri silme (`KVKK m. 11`) başvurularına süresinde gerekçeli yazılı yanıt verilmemesi. | EBYS/kayıtlı başvuru takibi, `4982` sayılı Kanun akıbet sorgusu ve SLA ölçümü. |

---

## 2. Mesai Dışı Mesaj Baskısı ve Bağlantıyı Kesme Hakkı (*Right to Disconnect*)

Süreklilik kazanan anlık mesajlaşma grupları (WhatsApp, Telegram, Discord vb.), e-posta ve çevrim içi proje panoları; araştırma görevlileri, proje bursiyerleri, öğrenciler ve idari personel açısından **"her an ulaşılabilir olma" (*always-on culture*)** beklentisi doğurmuştur. Akademik danışmanlık ve laboratuvar ortamında bu baskı; yanıtlama hızının "bağlılık" veya "çalışkanlık" göstergesi sayılması, gece geç saatte revizyon istenmesi ve yanıt geciktiğinde soğuk/cezalandırıcı tutum (`OA-03`, `ID-01`) şeklinde belirginleşir.

### 2.1. Karşılaştırmalı Uluslararası Çerçeve

| Ülke / Çerçeve | Temel Düzenleme ve Tarih | Düzenlemenin Özü | Yükseköğretim İçin Çıkarım |
| :--- | :--- | :--- | :--- |
| **Fransa** | ***Loi n° 2016-1088*** (*Loi Travail / Loi El Khomri*, 8 Ağustos 2016; yürürlük **1 Ocak 2017**; *Code du travail* **`L2242-17`**) | Bağlantıyı kesme hakkı (*droit à la déconnexion*), yıllık toplu pazarlık başlıkları arasına alınmıştır. Uzlaşma sağlanamayan işyerlerinde işveren, çalışan temsilcisi görüşüyle dijital araç kullanımını düzenleyen bir **tüzük/şart** (*charte*) yayımlamak ve yönetici/çalışan farkındalık eğitimi sunmakla yükümlüdür. | Üniversite ve fakültelerde salt "iyi niyet" çağrısı yerine **yazılı dijital iletişim şartı** ve yönetici eğitimi gerekir. |
| **Avustralya** | ***Fair Work Legislation Amendment (Closing Loopholes No. 2) Act 2024*** (yürürlük: büyük/orta işverenlerde **26 Ağustos 2024**, 15'ten az çalışanlı küçük işverenlerde **26 Ağustos 2025**) | Çalışanlara, makul olmayan hâller saklı kalmak üzere, çalışma saatleri dışında işveren veya üçüncü kişilerden gelen iş amaçlı iletişimleri **izlemeyi, okumayı veya yanıtlamayı reddetme hakkı** tanınmıştır. Makullük değerlendirmesinde iletişimin amacı, yönteminin rahatsızlık düzeyi, ek ödeme/görev niteliği ve kişisel/ailevi koşullar gözetilir. | "Aciliyet" iddiası soyut bırakılmamalı; mesai dışı iletişim hakkının istisnası **dar ve ölçülebilir** tanımlanmalıdır. |
| **Avrupa Birliği (AB)** | **`2003/88/EC`** sayılı Çalışma Süresi Direktifi ve Avrupa Parlamentosu **`2019/2181(INL)`** sayılı Kararı (**21 Ocak 2021**) | `2003/88/EC` asgari günlük ve haftalık dinlenme sürelerini güvenceye alır. Avrupa Parlamentosu'nun `2019/2181(INL)` sayılı yasama girişimi kararı; dijital araçlar üzerinden mesai dışı çalışmanın önlenmesi, çalışma süresinin nesnel ölçümü ve bağlantıyı kesme hakkının olumsuz yaptırıma konu edilmemesi için AB düzeyinde direktif çağrısı yapmıştır. | Dinlenme hakkı ve iş sağlığı güvenliği, dijital iletişim politikasının ayrılmaz temelidir. |
| **ILO Çerçevesi** | **`C190` Sözleşmesi ve `R206` Tavsiye Kararı** | Çalışma yaşamında şiddet ve taciz yasağını yalnızca fiziksel işyeriyle sınırlamaz; işle bağlantılı **dijital iletişim araçları** üzerinden gerçekleşen psikolojik şiddet ve taciz davranışlarını da koruma kapsamına alır. | Çevrim içi mesajlaşma kanalları, kurumsal şiddet ve taciz önleme politikasının **doğrudan kapsamı** içinde yer almalıdır. |

### 2.2. Türkiye Mevzuatı Bağlamında Değerlendirme

Türkiye'de doğrudan "Bağlantıyı Kesme Hakkı" başlıklı müstakil bir kanun maddesi henüz yürürlükte değildir; ancak yürürlükteki normlar, mesai dışı sistematik baskıyı sınırlandıran güçlü bir hukuki zemin oluşturur:

- **`4857` sayılı İş Kanunu ve `6098` sayılı TBK `m. 417`:** Özellikle vakıf üniversitelerinde çalışan idari/destek personeli ve `4/D` sürekli işçiler bakımından çalışma süresi sınırları ile işverenin çalışanı **psikolojik tacize ve kişilik hakkı ihlallerine karşı koruma yükümlülüğü** birlikte uygulanır. Sürekli mesai dışı erişilebilirlik dayatması, somut olayın sürekliliği ve ağırlığına göre `TBK m. 417` kapsamında koruma yükümlülüğünün ihlali tartışmasına konu olabilir.
- **`657` sayılı Devlet Memurları Kanunu:** Kamu çalışanlarının çalışma saatleri ve izin hakları kanunla tanımlıdır; müracaat ve şikâyet hakkı (`m. 21`) çerçevesinde ölçüsüz görev talepleri idari denetime açılabilir.
- **`2025/3` sayılı Cumhurbaşkanlığı Genelgesi** (**6 Mart 2025**, RG **`32833`**): Önleme sorumluluğunun öncelikle **işveren ve yöneticilerde** olduğunu ve eğitim/farkındalık faaliyetlerinin kurumsal yükümlülük niteliği taşıdığını vurgular. Bu genelge, üniversitelerin dijital iletişim saatleri politikası yayımlaması için güçlü bir idari dayanak sağlar.
- **Öğrenci ve Bursiyer Boyutu:** `2547` sayılı Kanun `m. 46` kapsamındaki kısmi zamanlı öğrenciler ve `5510 m. 5/b` kapsamındaki proje bursiyerleri `4857` sayılı İş Kanunu iş güvencesi dışında olduğundan en yüksek kırılganlığı taşır; bu nedenle yazılı **danışman–öğrenci / laboratuvar mutabakat metinleri** kritik önleyici araçtır (bkz. [Danışman–Öğrenci Mutabakat Metni](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md)).

### 2.3. Uygulanabilir Bölüm ve Laboratuvar İletişim Saatleri Standardı

Bölüm kurulları, araştırma grupları ve enstitüler aşağıdaki **7 maddelik asgari standardı** dönem başında ilan ederek uygulayabilir:

1. **Tek Resmî Kanal:** Ders duyurusu, ödev revizyonu, toplantı ve görev dağılımları yalnızca kurumsal **LMS** veya **kurumsal e-posta** üzerinden yapılır. Özel telefon numaralarına dayalı gayriresmî mesajlaşma gruplarında resmî karar veya son tarih ilan edilmez.
2. **Çekirdek İletişim Penceresi:** Acil güvenlik/can sağlığı durumu haricinde kurumsal iletişim **hafta içi mesai saatleri** (ör. `09:00–17:30`) içinde yürütülür; akşam, hafta sonu ve resmî tatillerde gönderilen iletiler **zamanlanmış gönderim** (*scheduled send*) ile ilk iş gününe planlanır.
3. **Asimetrik Yanıt Beklentisi Yasağı:** Çekirdek saatler dışında gönderilen e-posta veya mesajlara **aynı akşam veya hafta sonu yanıt verme zorunluluğu yoktur**. Yanıt süresi kural olarak **2 iş günü** olarak tanımlanır.
4. **Dar "Acil Durum" Tanımı:** Mesai dışı telefon/anlık mesaj yalnızca **laboratuvar/cihaz güvenliği, insan/hayvan denek güvenliği, veri kaybı tehlikesi** veya önceden yazılı planlanmış deney takvimi aksaması gibi somut hâllerle sınırlıdır.
5. **Olumsuz Değerlendirme Yasağı:** Mesai dışı mesajlara yanıt vermemek ders notu, tez değerlendirmesi, burs yenileme veya performans puanı açısından olumsuz ölçüt olarak kullanılamaz.
6. **Bildirim Sınırlandırma Hakkı:** Öğrenci ve personel, mesai dışı saatlerde iş/ders grubu bildirimlerini sessize alma hakkına sahiptir; bu durum "ilgisizlik" veya "iletişim kopukluğu" sayılmaz.
7. **Klinik/Saha İstisnası:** Tıp/sağlık nöbetleri veya vardiyalı laboratuvar deneyleri, yazılı nöbet/vardiya çizelgesi ve dinlenme hakkı güvenceleriyle ayrıca düzenlenir (bkz. [Rapor #15: Staj, Klinik ve Saha Uygulamaları](./staj-klinik-ve-saha-uygulamalari-mobbing-raporu.md)).

---

## 3. Çevrim İçi Eğitimde Kamera, Ekran Kaydı ve Dijital Gözetim Sınırları

Uzaktan ve hibrit eğitimde canlı derslere zorunlu kamera açtırma, arka planın veya ev ortamının izlenmesi, otomatik dikkat/yüz takibi eklentileri ve yoğun üçüncü taraf çevrim içi sınav gözetim (*proctoring*) yazılımları; **özel hayatın gizliliği**, **kişisel verilerin korunması** ve **eğitimde fırsat eşitliği** bakımından ciddi riskler yaratır.

### 3.1. `6698` Sayılı KVKK ve `TCK m. 132–134` Çerçevesi

| Hukuki Dayanak | Temel Kural / İlke | Çevrim İçi Eğitim ve Gözetimdeki Doğrudan Sınırı |
| :--- | :--- | :--- |
| **`KVKK m. 4`** *(Genel İlkeler)* | Hukuka ve dürüstlük kurallarına uygunluk; belirli, açık ve meşru amaç; **amaçla bağlantılı, sınırlı ve ölçülü olma** (*veri minimizasyonu*); gerektiği kadar muhafaza. | Bir dersin işlenmesi için öğrencinin ev içi ortamının sürekli kaydedilmesi, kimlik kartının bulut tabanlı üçüncü taraf sunucularda süresiz tutulması veya biyometrik yüz/göz hareketi profillemesi **ölçüsüzlük riski** taşır. |
| **`KVKK m. 5` ve `m. 6`** *(İşleme Şartları ve Özel Nitelikli Veri)* | Kişisel veri işleme kanuni bir işleme şartına dayanmalı; biyometrik veriler gibi özel nitelikli veriler için daha sıkı güvenceler aranmalıdır. | "Sınava girebilmek için kabul etmek zorundasın" baskısı altında alınan onay, **özgür iradeyle verilmiş açık rıza** niteliğini kaybeder; mümkün olan her durumda açık rıza yerine daha az veri toplayan alternatif ölçme yöntemi sunulmalıdır. |
| **`KVKK m. 10` ve `m. 11`** *(Aydınlatma ve İlgili Kişi Hakları)* | Veri sorumlusu; veri işleme amacını, aktarım alıcılarını, toplama yöntemini/hukuki sebebini ve hakları önceden bildirir. | Ders veya sınav kaydı alınacaksa kayıt **başlamadan önce** açık aydınlatma yapılmalı; kayıtların kimlerle paylaşılacağı, yurt dışına aktarılıp aktarılmadığı ve **ne zaman silineceği/imha edileceği** yazılı ilan edilmelidir. |
| **`TCK m. 132–134`** *(Haberleşme ve Özel Hayatın Gizliliği)* | Kişiler arasındaki haberleşmenin ve özel hayatın gizliliğinin hukuka aykırı ihlali ile ses/görüntü kayıtlarının izinsiz alınması/ifşası suç teşkil edebilir. | Canlı ders ekran görüntülerinin veya öğrenci kamerasından alınan kesitlerin alay/ifşa amacıyla ders dışı platformlarda paylaşılması (`AD-05`) cezai ve idari sorumluluk riski doğurur. Aynı şekilde öğrencilerin de kendilerini korumak amacıyla **izinsiz gizli kayıt** almaması gerekir (bkz. [Delil ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)). |

### 3.2. Çevrim İçi Sınav Gözetim (*Proctoring*) Orantılılık İlkeleri ve Riskleri

Sınav güvenliği meşru bir amaç olmakla birlikte, kullanılan dijital gözetim araçlarının **gereklilik, elverişlilik ve orantılılık** süzgecinden geçirilmesi gerekir:

- **Sosyoteknik ve Erişilebilirlik Eşitsizliği:** Kalabalık veya paylaşımlı ev ortamı, düşük bant genişliği, eski donanım, engellilik durumu (`ID-07` / `5378` sayılı Kanun ve `27672` RG Yönetmeliği) ya da nöroçeşitlilik özellikleri (ör. ekrana uzun süre sabit bakamama, yüksek ses hassasiyeti) otomatik "şüpheli davranış" algoritmaları tarafından **yanlış biçimde kopya emaresi** olarak işaretlenebilmektedir.
- **Psikolojik Baskı ve Sınav Performansına Etki:** Sürekli ekran/kamera kaydı ve otomatik "bakış yönü/oda tarama" uyarıları; test kaygısını artırarak öğrencinin adil değerlendirme hakkını zedeleyebilir.
- **Otomatik Karar ve Yaptırım Yasağı:** Otomatik gözetim yazılımlarının ürettiği "risk bayrağı" hiçbir koşulda tek başına kopya tespiti veya disiplin cezası dayanağı olamaz; her iddia somut, insan tarafından doğrulanmış inceleme ve öğrenci savunmasını gerektirir.
- **Önerilen Kademeli Tasarım:**
  1. **Birincil Tercih (En Az Müdahaleci):** Açık kitap/açık kaynaklı uygulama sınavları, kişiselleştirilmiş problem setleri, aşamalı taslak teslimleri, vaka analizi ve kısa sözlü doğrulama.
  2. **İkincil Tercih (Orta Düzey):** Süre sınırlı LMS sınavı, karıştırılmış soru havuzu ve beyana dayalı akademik dürüstlük taahhüdü.
  3. **Son Çare (Yüksek Gözetim):** Yalnızca zorunlu ve yüksek riskli yeterlilik sınavlarında, önceden **yazılı KVKK aydınlatması**, **yurt içi/güvenli saklama**, **sınırlı imha süresi**, **alternatif yüz yüze sınav seçeneği** ve **makul düzenleme (engellilik/teknik sorun)** güvenceleri sağlanarak uygulanabilir.

---

## 4. Yapay Zekâ Tespit Araçları (*AI Detectors*) ve Haksız İntihal/Disiplin Suçlamaları

Üretken yapay zekâ araçlarının yaygınlaşmasıyla birlikte, bazı öğretim elemanları ve kurumlar ödev, tez bölümü veya makale taslaklarını ticari **"yapay zekâ tespit araçlarından"** geçirmekte ve çıkan yüzdelik skorları doğrudan kopya, intihal veya disiplin suçu kanıtı gibi kullanmaktadır. Bu uygulama, bilimsel geçerlik ve hukuki ispat standardı açısından **ağır hata ve haksızlık riski** taşır.

### 4.1. Olasılıksal Skorların Tek Başına Kesin Delil Sayılamaması

1. **İstatistiksel Tahmin vs. Doğrulanmış İntihal:** Klasik benzerlik tarama yazılımları belirli bir metin parçasının mevcut bir kaynakla örtüşmesini gösterir (bunun dahi insan değerlendirmesi gerekir; kaynakça, doğrudan alıntı veya kalıp metodoloji ifadeleri elenmelidir). Buna karşılık *AI detector* araçları **metnin kökenini bulmaz**; kelime dizilimlerinin öngörülebilirlik (*perplexity*) ve cümle yapısı değişkenliği (*burstiness*) gibi istatistiksel özelliklerine bakarak **olasılıksal bir tahmin** üretir.
2. **Yanlış Pozitif (*False Positive*) Riski:** Düzenli, resmi, akademik kalıplara uygun veya özenle düzeltilmiş insan metinleri bu araçlar tarafından hatalı biçimde "yapay zekâ üretimi" olarak etiketlenebilmektedir. Özellikle:
   - **Ana dili İngilizce (veya eğitim dili) olmayan öğrenciler ve araştırmacılar**, daha sınırlı kelime çeşitliliği ve standart akademik bağlaç kalıpları kullandıkları için orantısız biçimde yanlış pozitif riskiyle karşılaşırlar.
   - **Teknik, hukuki ve metodolojik metinler** (yöntem bölümleri, mevzuat atıfları, standart tanımlamalar, formül açıklamaları) doğası gereği düşük değişkenlik gösterdiğinden hatalı işaretlemeye açıktır.
   - **Dilbilgisi ve yazım denetimi desteği alan** ya da erişilebilirlik/makul düzenleme kapsamında yardımcı araç kullanan engelli öğrenciler haksız suçlama riski altındadır.
3. **Kapalı Kutu (*Black-Box*) ve Tekrarlanabilirlik Sorunu:** Ticari tespit araçlarının modelleri ve eğitim verileri şeffaf değildir; aynı metin farklı araçlarda veya aynı aracın farklı sürümlerinde tamamen çelişkili skorlar üretebilir. Denetlenemeyen bir algoritma çıktısına dayanarak öğrenci hakkında yaptırım uygulanması **adil yargılanma ve gerekçeli karar ilkeleriyle bağdaşmaz**.

### 4.2. Hukuki Çerçeve: `2547 m. 54` ve İspat Güvenceleri

`2547` sayılı Yükseköğretim Kanunu **`m. 54`** (öğrenci disiplin işleri) ve genel idare hukuku ilkeleri çerçevesinde, haksız bir intihal veya yapay zekâ kullanım suçlamasına karşı şu güvenceler geçerlidir:

- **Soruşturma ve Somut Delil Zorunluluğu:** Disiplin cezası (kınama, uzaklaştırma veya yükseköğretim kurumundan çıkarma) ancak somut, denetlenebilir ve hukuka uygun delillerle sabit fiil için verilebilir; varsayım, sezgi veya tek başına olasılıksal yazılım skoru disiplin yaptırımına esas teşkil edemez.
- **Savunma Hakkı:** `2547 m. 54` uyarınca öğrenciye isnat edilen fiil ve dayanağı açıkça bildirilmeden, **sözlü veya yazılı savunma hakkı** tanınmadan ceza verilemez. Savunma hazırlayabilmek için ilgili tespit raporunun tamamının (yalnızca tek bir yüzde sayısının değil) paylaşılması gerekir.
- **Gerekçeli Karar ve İtiraz/Yargı Yolu:** Verilen not sıfırlama veya disiplin kararı somut gerekçeye dayanmalıdır. Öğrenci; kurum içi itiraz, idari başvuru (`4982` sayılı Kanun kapsamında dayanak belge/rubrik talebi), devlet üniversitelerinde **KDK (`6328`)**, ayrımcılık temeli varsa **TİHEK (`6701`)** ve **İdare Mahkemesi** nezdinde iptal davası yollarına başvurabilir (süreler hak düşürücü olduğundan tebliğ tarihi kaydedilmeli ve hukuki destek alınmalıdır).
- **Bilimsel Yayın / Lisansüstü Tez Boyutu:** Akademik personel ve lisansüstü yayınlarda ise bilimsel araştırma ve yayın etiği iddiaları için **`2547 m. 53/A`** kapsamında **Bilimsel Araştırma ve Yayın Etiği Kurulu** ön incelemesi zorunludur (bkz. [Rapor #13: Akademik Etik, Yazarlık ve Proje Şiddeti](./akademik-etik-yazarlik-ve-proje-siddeti-raporu.md)).

### 4.3. Süreç Kanıtı (*Process Evidence*) Matrisi

Bir metnin özgün ve öğrenci/araştırmacı tarafından üretildiğini göstermenin en güvenilir yolu, **son ürün skoruna değil üretim sürecine** ait zaman damgalı kanıtların sunulmasıdır:

| Kanıt Türü | Ne Gösterir? | Pratik Saklama Önerisi |
| :--- | :--- | :--- |
| **Taslak Sürüm Geçmişi** | Metnin tek seferde yapıştırılmayıp kademeli olarak yazıldığını, silindiğini ve geliştirildiğini. | Google Docs / Word / LibreOffice "Sürüm Geçmişi" açık çalışın; ara taslakları tarihli adlarla (`taslak_v1`, `v2`, `final`) saklayın. |
| **Git / Overleaf / LaTeX Geçmişi** | Teknik ödev, kod ve tezlerde *commit* zaman damgalarını ve satır bazlı değişiklikleri. | Düzenli ve anlamlı ara kayıtlar (*commit*) alın; yalnızca teslim gününde tek yükleme yapmayın. |
| **Kaynak Okuma Notları ve Atıf Havuzu** | Kullanılan kaynakların gerçekten okunduğunu ve alıntıların nasıl sentezlendiğini. | Zotero/Mendeley kayıtları, altı çizili PDF notları ve el yazısı/dijital özetleri koruyun. |
| **Araştırma/Analiz Çıktıları ve Ham Veri** | Bulguların gerçek veri/kod çalıştırmasına dayandığını. | Ham veri, analiz betikleri, deney günlüğü ve çizelge çıktılarının yedeğini tutun. |
| **Sözlü Kavram Doğrulaması** | Öğrencinin kendi argümanlarını, yöntem tercihlerini ve kaynak seçimini canlı olarak açıklayabildiğini. | Savunma veya görüşmede temel karar gerekçelerinizi (neden bu yöntem, hangi kaynak neden dışlandı) özetlemeye hazır olun. |

### 4.4. Haksız Yapay Zekâ / İntihal Suçlamasına Karşı Adım Adım İtiraz Protokolü

```
[1. Sakin Kal & Tebliğ Tarihini Kaydet]
    → İthamın yazılı bildirilmesini, kullanılan aracın adını, sürümünü ve
      ham raporun tamamını kurumsal e-postayla / EBYS üzerinden talep et.
            │
            ▼
[2. Süreç Kanıtı Paketini Derle]
    → Taslak sürüm geçmişi, Google Docs/Word/Git zaman damgaları,
      okuma notları, ham veri/kod ve önceki ödev örneklerini tarih sırasıyla topla.
            │
            ▼
[3. Yazılı Teknik İtiraz ve Sözlü Doğrulama Talebi]
    → "Olasılıksal skorun kesin delil olamayacağını" nesnel ve sakin bir dille
      açıkla; süreç kanıtlarını ekle ve açık uçlu sözlü kavram doğrulama
      görüşmesi talep et (ders izlencesinde yapay zekâ kullanım politikası
      ilan edilmemişse bunu da not et).
            │
            ▼
[4. Resmî İnceleme ve Üst Başvuru Kanalları]
    → Haksız not kırımı / sıfırlama sürerse: Dekanlık/Enstitüye evrak kayıtlı
      maddi hata ve yeniden değerlendirme dilekçesi ver (bkz. Dilekçe İskeletleri).
    → Disiplin süreci başlatıldıysa: 2547 m. 54 kapsamında yazılı/sözlü savunma
      hakkını kullan; gerekçeli karar ve tebliğ sonrası itiraz/idari yargı sürelerini
      bir hukukçu ile kontrol et.
```

> [!TIP]
> **Akademisyenler İçin Sınır Çizgisi:** Şüphe hâlinde öğrenciyi doğrudan sınıf önünde suçlamak (`OA-04`) veya otomatik skora dayanarak not sıfırlamak (`OA-01`) yerine; öğrenciyle **birebir, önyargısız ve yapılandırılmış kısa bir sözlü kavram doğrulama görüşmesi** yapmak ve yazılı ders izlencesinde hangi yapay zekâ kullanımına (ör. yazım denetimi, beyin fırtınası, kod hata ayıklama) izin verildiğini **dönem başında açıkça duyurmak** en yüksek koruyucu etkiyi sağlar.

---

## 5. Önleyici Üniversite Politikası ve Değerlendirme Tasarımı

Dijital gözetim ve yapay zekâ kaynaklı mobbing riskini azaltmak, bireysel uyuşmazlıkları çözmekten ziyade **değerlendirme ve iletişim mimarisini yeniden tasarlamayı** gerektirir. Aşağıdaki akış şeması, bir üniversitenin dönem başından itiraz aşamasına kadar kurması gereken önleyici güvence döngüsünü özetler:

```mermaid
flowchart TD
    A["Dönem Başı: Yazılı Dijital Politika ve Şeffaf İzlence"] --> B["İletişim Saatleri Standardı (Çekirdek Saat + Tek Resmî Kanal)"]
    A --> C["Açık Yapay Zekâ Kullanım Kılavuzu ve Rubrik İlânı"]
    A --> D["Ölçülü Ölçme Tasarımı (Proje, Taslak, Açık Kitap, Sözlü Doğrulama)"]
    B --> E["Mesai Dışı Baskı Koruması (Bağlantıyı Kesme Hakkı)"]
    D --> F["KVKK m. 4 / m. 10 Uyumlu Aydınlatma ve Alternatif Sınav Hakkı"]
    C --> G{"Şüpheli Çıktı veya İtiraz Var mı?"}
    G -- "Hayır" --> H["Rubriğe Dayalı Gerekçeli Değerlendirme"]
    G -- "Evet" --> I["AI Detector Skoru Tek Başına Delil Sayılmaz"]
    I --> J["Süreç Kanıtı İncelemesi ve Birebir Sözlü Doğrulama"]
    J --> K{"Uyuşmazlık Çözüldü mü?"}
    K -- "Evet" --> H
    K -- "Hayır" --> L["2547 m. 54 Savunma Hakkı / Ombudsmanlık / İtiraz ve Yargı Yolu"]
```

### 5.1. Depo İçi Önleyici Uygulama Bağlantıları

| Politika Katmanı | Kullanılacak Hazır Depo Aracı | Hedeflenen Risk |
| :--- | :--- | :--- |
| **İletişim ve Sınır Yönetimi** | [İletişim ve Sınır Koyma Şablonları](../araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md) · [Danışman–Öğrenci Mutabakat Metni](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) | `OA-03`, `ID-01` |
| **Şeffaf Değerlendirme ve Süreç Kanıtı** | [Şeffaf Değerlendirme Rubriği](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md) · [Proje Yazarlık ve Katkı Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) | `OA-01`, `OA-06` |
| **Dijital Grup ve İfşa Önleme** | [Topluluk Davranış Kuralları](../cozum-tasarimlari/topluluk-davranis-kurallari.md) · [Akran ve Dijital Zorbalık Raporu](./akran-ve-dijital-zorbalik-raporu.md) | `AD-04`, `AD-05` |
| **Hukuka Uygun Belgeleme ve KVKK** | [Delil ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) · [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) | `OA-04`, `ID-04` |
| **Bağımsız İnceleme ve Başvuru** | [Bağımsız Kampüs Ombudsmanlığı Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) · [Dilekçe İskeletleri](../araclar-ve-sablonlar/dilekce-iskeletleri.md) · [KDK ve TİHEK Emsal Kararları](./kdk-ve-tihek-emsal-kararlari.md) | `OA-01`, `OA-04`, `ID-04` |
