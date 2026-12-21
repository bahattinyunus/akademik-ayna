# Kampüs Ombudsmanlığı ve Destek Birimi Kriz ve Başvuru Akışı Protokolü (0–180. Gün SOP)

![Misilleme karşıtı koruma kalkanı illüstrasyonu](../gorseller/misilleme-karsiti-koruma-kalkani.jpg)

Bu Standart İşletim Prosedürü (SOP); bağımsız kampüs ombudsmanı veya destek birimi görevlilerinin bir başvuruyu aldığı ilk günden (`Gün 0`) 180. gün misilleme kontrol takibi ve yıllık anonim şeffaflık raporu aktarımına kadar izleyeceği operasyonel adımları tanımlar. Çerçeve, [Bağımsız Kampüs Ombudsmanlığı Tasarım Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) ve [Örnek Üniversite Yönergesi](../araclar-ve-sablonlar/ornek-universite-yonergesi.md) ile uyumlu olarak kurgulanmıştır.

> **Hukuki Bilgilendirme Uyarısı:** Bu belge yalnızca kurum içi operasyonel süreç tasarımı ve bilgilendirme amacıyla hazırlanmış **örnek SOP metnidir**; bağlayıcı mevzuat, hukuki danışmanlık veya avukatlık görüşü yerine geçmez. Kurum tarafından yürürlüğe alınmadan önce; **Hukuk Müşavirliği**, ilgili kurullar ve güncel resmî mevzuat metinleri (`mevzuat.gov.tr`, `resmigazete.gov.tr`) üzerinden devlet veya vakıf üniversitesi statüsüne göre teyit ve uyarlanması zorunludur. Metinde herhangi bir gerçek kişiye veya kuruma ait kişisel veri (PII) bulunmamaktadır; köşeli parantezli alanlar (`[...]`) kurumsal uyarlama yer tutucusudur.

---

## 1. Uçtan Uca Süreç Akışı (0–180. Gün)

```mermaid
flowchart TD
    A["Başvuru Alındı (Gün 0)"] --> B{"Yakın / Ciddi Zarar Riski var mı?"}
    B -->|"Evet"| C["Dar Gizlilik İstisnası ve Acil Güvenlik Müdahalesi"]
    C --> D["Asgari Bilgi Paylaşımı + Şifreli İstisna Tutanağı"]
    B -->|"Hayır"| E["Gün 0-2: Gizli Alındı, Takip No ve Notice Uyarısı"]
    D --> E
    E --> F{"Gün 3-7: Çıkar Çatışması Taraması"}
    F -->|"Var / Algılanan Bağ"| G["Otomatik Çekilme ve Yedek / Bağımsız Uzmana Devir"]
    G --> H["Gün 3-7: Ön Değerlendirme ve Kanal Seçimi"]
    F -->|"Yok"| H
    H --> I{"Çift Kanallı Yönlendirme"}
    I -->|"Gönüllü Rıza + Uygun Vaka"| J["Gün 8-27: Önleyici Arabuluculuk (20 İş Günü SLA)"]
    I -->|"Ağır İhlal / Rızalı Resmî Talep"| K["Gün 8-27: Yapılandırılmış Resmî Dosya İletimi"]
    I -->|"Kapsam Dışı"| L["Kurum İçi / Dışı Rehberlik ve Kapanış"]
    J --> M["Mutabakat Özeti veya Kapanış Notu"]
    K --> N["2547 m. 53/C ve Dış Merci Süre Hatırlatması"]
    M --> O["Geçici Misilleme Koruma Tedbirleri (En Fazla 90 Gün)"]
    N --> O
    O --> P["Gün 60: Misilleme Kontrol Takibi"]
    P --> Q{"Risk Sinyali var mı?"}
    Q -->|"Evet"| R["Yeniden Koruma / İvedilikle Resmî Yönlendirme"]
    R --> S["Gün 180: Son Misilleme Kontrol Takibi"]
    Q -->|"Hayır"| S
    S --> T["Ham Notların İmhası (30 İş Günü) ve Arşiv Saklama"]
    T --> U["k>=10 Uyumlu Anonim Kapanış ve Yıllık Şeffaflık Raporu"]
```

---

## 2. Rol ve Yetki Sınırları Özeti

| Rol | Yapabilir | Yapamaz |
| :--- | :--- | :--- |
| **Ombudsman / Ofis Uzmanı** | Gizli dinleme, hak/süre bilgilendirmesi, önleyici arabuluculuk, yapılandırılmış resmî yönlendirme, geçici tedbir önerisi, 60./180. gün takip | Disiplin soruşturması açma, zorunlu ifade alma, ceza verme, idari işlem iptali, hukuki karar üretme |
| **Karma Denetim Kurulu** | Usul uyumu, SLA performansı, çıkar çatışması bildirimleri ve yıllık anonim rapor onayı | Bireysel dosya içeriğine veya taraf kimlik bilgilerine erişme |
| **Fakülte / Bölüm / Üst Yönetim** | Geçici koruyucu tedbirleri tarafsız biçimde uygulama, resmî kanalda yetkili inceleme yürütme | Devam eden dosya hakkında Ofis'e talimat verme, gizli görüşme kaydı talep etme |

---

## 3. Adım Adım Standart İşletim Prosedürü (0–180. Gün)

### Aşama 1 — Gün 0–2: Gizli Alındı, Takip No ve Acil Risk Kontrolü (SLA: 2 İş Günü)

1. **Güvenli kayıt açılışı:** Başvuru `[Güvenli Başvuru Portalı]`, şifreli e-posta, kapalı posta veya yüz yüze randevuyla ulaştığında üniversitenin genel EBYS/ortak sürücüsüne kimlik içeren gayriresmî not **girilmez**. Yalnızca MFA korumalı, erişim loglu ve şifreli Ofis ortamında **gizli takip numarası** üretilir (örn. `[YIL]-[KOD]`).
2. **Yakın/ciddi zarar riski kontrolü (dar gizlilik istisnası):** İlk 24 saat içinde fiziksel şiddet, ağır tehdit, kendine/başkasına zarar veya kanunen bildirimi zorunlu ağır suç şüphesi taranır.
   - **Risk yoksa:** Standart gizlilik ve rıza ilkesi uygulanır.
   - **Risk varsa:** Yalnızca **asgari bilgi paylaşımı** ilkesiyle gizlilik istisnası işletilir; acil güvenlik/sağlık mercilerine bildirim yapılır. Güvenlik riskini artırmadıkça başvuru sahibine en kısa sürede bilgi verilir ve istisnanın gerekçesi, zamanı ve paylaşılan asgari kapsam şifreli kayıt altına alınır.
3. **Yazılı alındı bildirimi (en geç 2 iş günü):** Başvuru sahibine onayladığı güvenli kanaldan şu 5 unsur iletilir:
   - Gizli takip numarası
   - Atanan temsilci/uzman bilgisi (çıkar çatışması kontrolüne tabi)
   - ***Notice* (resmî bildirim) ayrımı uyarısı:** Önleyici/gayriresmî kanala başvurmanın kurum açısından resmî şikâyet dilekçesi, tebligat, disiplin soruşturması başlangıcı veya zamanaşımı/hak düşürücü süreleri kesen işlem anlamına **gelmediği**
   - Gizlilik sınırları ve dar istisna özeti
   - Acil psikososyal destek ve [hukuka uygun delil/kayıt sınırları](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) hatırlatması (özellikle izinsiz ses/görüntü kaydı riski)
4. **Süre hassasiyeti bayrağı:** Yakın güvenlik riski veya dolmak üzere olan hak düşürücü/zamanaşımı süresi tespit edilirse 2 ve 7 iş günlük SLA beklenmeksizin **ivedilikle** Aşama 2 ve 3'e geçilir.

**Çıktı:** Gizli takip numarası, acil risk kontrol formu (Evet/Hayır + varsa istisna tutanağı), yazılı alındı bildirimi.

---

### Aşama 2 — Gün 3–7: Çıkar Çatışması Taraması, Ön Değerlendirme ve Çift Kanallı Yönlendirme (SLA: 7 İş Günü)

1. **Çıkar çatışması taraması ve otomatik çekilme:** Atanan görevli, taraflarla veya ilgili birimle doğrudan/dolaylı hiyerarşik, ailevi, ekonomik, kişisel, ortak proje/yayın, tez danışmanlığı veya jüri üyeliği bağı olup olmadığını kontrol eder.
   - Gerçek veya **algılanan** bağ varsa görevli, taraf itirazını beklemeksizin **derhâl ve otomatik olarak çekilir**; dosya yedek uzmana devredilir.
   - Şikâyet Ofis Başkanı/Ombudsman, Kurul üyesi, Rektör veya üst yönetim üyesine ilişkinse ilgili kişi süreçten tamamen dışlanır; dosya **kurum dışı bağımsız gözlemci** gözetiminde bağımsız arabulucu/uzmana yönlendirilir ve dış merciler hakkında bilgi verilir.
2. **Ön değerlendirme görüşmesi (yorumsuz olgu tespiti):** Başvuru sahibinin onayıyla tarih dizini, ilişkili belge izleri, eksen kodu (`OA`, `AA`, `AD`, `ID`) ve varsa önceki başvuru kayıtları incelenir ([Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) formatıyla uyumlu).
   - **Sık yapılan usul hataları kontrolü:** [Başvuru Başarı ve Başarısızlık Otopsisi](../saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md) bulguları doğrultusunda şu 4 kritik nokta en başta doğrulanır:
     1. Önceki resmî başvuruların EBYS tarih/sayı izi var mı?
     2. Kişinin statüsüne göre doğru merci hangisi (devlet vs. vakıf üniversitesi; akademik vs. idari/destek personeli; öğrenci)?
     3. Tekil olay mı yoksa tekrarlayan örüntü / usul ihlali mi var?
     4. Hukuka aykırı gizli kayıt veya KVKK ihlali riski taşıyan materyal mevcut mu?
3. **Çift kanallı yönlendirme kararı (en geç 7. iş günü gerekçeli yazılı bildirim):**
   - **Kanal 1 — Önleyici/Gayriresmî Arabuluculuk:** Yalnızca **her iki tarafın özgür ve bilgilendirilmiş rızasıyla**; ağır şiddet, tehdit, cinsel taciz veya telafisi güç ağır güç asimetrisi **bulunmayan** dosyalarda önerilir.
   - **Kanal 2 — Resmî Disiplin ve Etik Yönlendirme:** Ağır ihlal, ayrımcılık, tehdit, araştırma etiği ihlali, misilleme veya tekrarlayan örüntü hâllerinde **başvuru sahibinin bilgilendirilmiş rızasıyla** yapılandırılmış dosya aktarımına karar verilir.
   - **Eksik bilgi/belge talebi:** En fazla 5 iş günü ek süre tanınır.
   - **Kapsam dışı:** Uygun kurum içi veya dışı mercilere rehberlik yapılarak dosya kapatılır.
   - *(Hatırlatma: Başvuru sahibi Kanal 1'i denemeden doğrudan Kanal 2'ye veya kurum dışı yasal mercilere başvurma hakkına her zaman sahiptir.)*

**Çıktı:** İmzalı/onaylı çıkar çatışması beyanı, eksen/risk etiketli ön değerlendirme notu, yazılı kanal yönlendirme bildirimi.

---

### Aşama 3 — Gün 8–27: Önleyici Arabuluculuk veya Yapılandırılmış Resmî Dosya İletimi

> **Süre Notu:** `Gün 8–27` penceresi, ön değerlendirme sonrası [Örnek Üniversite Yönergesi](../araclar-ve-sablonlar/ornek-universite-yonergesi.md) ile uyumlu **20 iş günlük** çözüm SLA'sını karşılar. Arabuluculukta yalnızca tarafların ortak yazılı rızasıyla bir defaya mahsus **en fazla 10 iş günü** ek süre kullanılabilir.

#### Seçenek A — Önleyici/Gayriresmî Arabuluculuk Kanalı
- Tarafların gizlilik ve gönüllülük taahhüdü yeniden teyit edilir; taraflar hiçbir biçimde oturuma zorlanamaz.
- Kolaylaştırıcı görüşme yalnızca **gelecekteki iletişim, görev ve çalışma düzenini** netleştirmeye odaklanır.
- **Mutabakat sağlanırsa:** Tarafların onayladığı **gizli mutabakat özeti** hazırlanır; bu belge disiplin suçu ikrarı olarak kullanılamaz.
- **Mutabakat sağlanamazsa / taraflardan biri çekilirse:** Gerekçesiz **kapanış notu** düzenlenir ve başvuru sahibine Kanal 2 ile dış başvuru hakları ve süreleri yazılı olarak yeniden hatırlatılır.

#### Seçenek B — Yapılandırılmış Resmî Dosya İletimi
- Dosya, başvuru sahibinin bilgilendirilmiş rızasıyla ve **yalnızca şu 4 başlığı** içerecek biçimde şifreli/gizli kanalla yetkili mercie (`2547` m. 53/53-A/54 uyarınca disiplin veya etik kurulu; `657`/`4857` kapsamında yetkili makamlar) iletilir:
  1. Yorumsuz olgu özeti ve kronolojik tarih dizini
  2. Başvuru sahibinin sunduğu hukuka uygun belge referansları
  3. Geçici koruyucu tedbir ve misilleme risk önerisi
  4. İlgili mevzuat ve statü koordinasyon notu (çapraz statü vakalarında —örn. öğrenci–akademik personel— mükerrer travmayı azaltmak için gizlilik uyum notu)
- **Kesin dışlama kuralı:** Gayriresmî/önleyici görüşmelerde alınan kişisel notlar ve duygusal aktarım kayıtları resmî yönlendirme dosyasına **kesinlikle eklenmez**.

#### Zorunlu Yazılı Süre Hatırlatması (`2547` m. 53/C ve Dış Merciler)
Resmî yönlendirme veya kapanış bildiriminde başvuru sahibine ilgili süreler yazılı olarak hatırlatılır ve güncel hükümlerin avukattan/resmî mevzuattan teyit edilmesi önerilir:
- **`2547` sayılı Kanun m. 53/C (soruşturmaya başlama ve ceza zamanaşımı):**
  - Uyarma, kınama, aylıktan/ücretten kesme ve kademe ilerlemesinin durdurulması cezalarında öğrenmeden itibaren **1 ay**,
  - Öğretim mesleğinden/kamu görevinden çıkarma cezasında öğrenmeden itibaren **6 ay** soruşturmaya başlama süresi,
  - Fiilin işlenmesinden itibaren **2 yıl** (çıkarma cezalarında **6 yıl**) ceza zamanaşımı.
- **Genel başvuru ve yargı süreleri (özet hatırlatma, ayrıntı için [Otopsi Raporu](../saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md)):**
  - İdari yargıda iptal davası: genel olarak **60 gün** (`2577` İYUK m. 7); idareye başvuruda zımni ret süresi **30 gün**.
  - **KDK** (devlet üniversiteleri): cevaptan/zımni retten itibaren **6 ay** (`6328` m. 17).
  - **TİHEK** (ayrımcılık temelli hâllerde): muhataba yazılı ön başvuru + **30 gün** cevap bekleme şartı (`6701` m. 17/2).
  - **İş hukuku** (vakıf üniversitesi idari/destek personeli gibi iş sözleşmesine tabi çalışanlar): dava şartı arabuluculuk (`7036` m. 3).
  - **AYM bireysel başvuru:** olağan yollar tükendikten sonra tebliğ veya öğrenmeden (UYAP'tan okuma dâhil) itibaren **30 gün** (`6216` m. 47).

**Çıktı:** Gizli mutabakat özeti / gerekçesiz kapanış notu veya yapılandırılmış resmî yönlendirme dosyası + yazılı süre hatırlatma belgesi.

---

### Aşama 4 — Geçici Misilleme Koruma Tedbirleri (Süreç Boyunca, En Fazla 90 Gün)

Başvuru sahibi veya tanıkların eğitim, araştırma ya da çalışma süreçlerinde olağan dışı veya cezalandırıcı değişiklik riski doğduğunda Ofis, **tarafsız yetkili makamlara** geçici koruma/izleme tedbiri önerir. Bu tedbirler karşı tarafı cezalandırma amacı taşımaz; süreklilik ve tarafsızlık güvencesidir.

| İzleme Alanı | Risk Sinyali Örneği | Örnek Geçici Tedbir |
| :--- | :--- | :--- |
| **Not / Sınav / Lab Değerlendirmesi** | Gerekçesiz rubrik değişikliği, ani not düşüşü, lab erişiminin kesilmesi | Bağımsız ikinci okuyucu/değerlendirici atanması, yazılı rubrik zorunluluğu |
| **Tez / Yeterlik / Jüri** | Tez kapsamının keyfî daraltılması, TİK/savunma jürisinde çıkar çatışması | Jüri bileşiminin gözden geçirilmesi, danışman/çalışma grubu değişikliği kolaylaştırması |
| **Görevlendirme / Ders Yükü / Burs** | Kapsam dışı angarya, ders/nöbet yükünde ani dengesizlik, burs kesilme tehdidi | Yazılı ve şeffaf görev dağılımı, geçici mekân/mesai düzenlemesi |
| **Performans / Kadro / Sözleşme** | Nesnel gerekçesiz olumsuz değerlendirme, sözleşme yenilememe girişimi | Nesnel ölçüt doğrulaması ve üst/çatışmasız kurul izleme kaydı |

- **Süre ve gözden geçirme:** Tedbirler en fazla **90 gün** için önerilir; ihtiyaç sürüyorsa gerekçe yenilenerek yeniden değerlendirilir ve nihai sonuç kesinleştiğinde gözden geçirilir.
- **Misilleme iddiasının önceliği:** Her türlü yeni misilleme şüphesi, asıl başvurudan **bağımsız ve öncelikli** olarak incelenir.

---

### Aşama 5 — Gün 60 ve Gün 180: Misilleme Kontrol Takibi

Dosyanın kapanmasından, mutabakat özetinin imzalanmasından veya resmî yönlendirmeden itibaren **60. ve 180. günlerde** Ofis aşağıdaki kontrolü uygular:

1. Başvuru sahibinin onayladığı güvenli kanal üzerinden kısa ve gizli kontrol iletişimi kurulur (gerektiğinde tanıklar için de ayrı güven kontrolü yapılır).
2. Kısa kontrol listesi teyit edilir:
   - [ ] Not, sınav, staj veya laboratuvar değerlendirmesinde olağan dışı değişiklik oldu mu?
   - [ ] Tez konusu, yeterlik, TİK veya savunma jürisinde baskı/değişiklik yaşandı mı?
   - [ ] Ders yükü, görevlendirme, proje rolü veya burs sürekliliğinde kısıtlama oldu mu?
   - [ ] Performans değerlendirmesi, kadro, sözleşme yenileme veya dışlama/referans tehdidi gelişti mi?
   - [ ] Gizlilik ihlali şüphesi oluştu mu?
3. **Eylem kuralı:**
   - **Risk yoksa:** Takip sonucu şifreli özet kayda işlenir; 60. günde dosya takvimde 180. güne taşınır, 180. günde Aşama 6'ya geçilir.
   - **Risk sinyali varsa:** 48 saat içinde yeniden önleyici koruma, geçici izleme tedbiri veya bilgilendirilmiş rızayla resmî yönlendirme başlatılır.

**Çıktı:** Tarihli 60. ve 180. gün takip sonucu (Risk Yok / Yeniden Eylem Başlatıldı).

---

### Aşama 6 — Kapanış, İmha ve `k >= 10` Uyumlu Yıllık Şeffaflık Raporu Aktarımı

#### 1. Saklama ve Güvenli İmha (KVKK Uyumu)
- **Gayriresmî/önleyici kanal ham notları:** Arabuluculuk veya danışma oturumlarına ait geçici çalışma notları, dosya kapanışından sonra —mevzuatta daha uzun zorunlu süre yoksa— en geç **30 iş günü** içinde geri döndürülemez biçimde imha edilir.
- **Yapılandırılmış yönlendirme ve arşiv kayıtları:** Alındı/kapanış özetleri, gizlilik istisnası tutanakları, resmî yönlendirme üst yazıları ve 60./180. gün takip sonuçları erişim kısıtlı ve şifreli arşivde **en az 5 yıl** *(daha uzun zamanaşımı veya devam eden yargı süreci varsa süreç kesinleşinceye kadar)* saklanır; süre sonunda KVKK'ya uygun olarak silinir, yok edilir veya geri döndürülemez biçimde anonimleştirilir.

#### 2. Yıllık Anonim Şeffaflık Raporu Veri Aktarım Kuralları (`k >= 10`)
Kapanan her dosyadan raporlama tablosuna **yalnızca kimlikten tamamen arındırılmış sayısal alanlar** aktarılır (ad-soyad, öğrenci/sicil no, IP adresi, kesin saat damgası, benzersiz birim-yıl-danışman kesişimi ve serbest metin **aktarılmaz**):
- Eksen kodu (`OA`, `AA`, `AD`, `ID`) ve kanal türü (önleyici / resmî yönlendirme)
- SLA süreleri: ilk alındı, ön değerlendirme, arabuluculuk/yönlendirme (raporda ortalama yerine/yanında **medyan, `IQR` ve `P90`** verilir)
- Sonuç türü, gizlilik ihlali / misilleme şikâyeti sayısı ve 60./180. gün takip tamamlama durumu

**İstatistiksel ifşa kontrolü (`k >= 10`):**
1. **Üst birim birleştirme:** `10`'un altında başvurusu olan bölüm/lab/alt birimler tekil raporlanmaz; fakülte/kampüs düzeyinde birleştirilir.
2. **Birincil bastırma:** `0 < n < 10` olan tüm kırılım hücreleri bastırılır (`n = 0` hücreleri de toplam sızıntısı yönünden kontrol edilir).
3. **İkincil (tamamlayıcı) bastırma:** Bastırılan hücrenin bulunduğu satır ve sütunda, toplamdan çıkarma yoluyla geri hesaplamayı engellemek için **en az bir ek hücre daha** bastırılır.
4. **Homojenlik kuralı:** `n >= 10` olsa bile tek kategori %100 veya karşı kategoriler toplamı `< 5` ise kesin yüzde yerine `> %90` / `< %10` aralığı yayımlanır.
5. **Tek tip bastırma etiketi:** Birincil ve ikincil bastırma ayrıştırılmaz; tamamı tek tip kodla (`SUPPRESSED_K10` veya `*`) işaretlenir ve statik yıllık tablo olarak yayımlanır.

---

## 4. Hızlı SLA ve Kontrol Listesi (Masaüstü Özeti)

- [ ] **Gün 0–2:** Takip no üretildi, yakın zarar riski tarandı (gerekirse dar istisna tutanağı), *notice* uyarısı içeren gizli alındı gönderildi.
- [ ] **Gün 3–7:** Çıkar çatışması beyanı tamamlandı (bağ varsa otomatik çekilme), statü/merci/delil riski kontrol edildi, kanal kararı yazılı bildirildi.
- [ ] **Gün 8–27:** Arabuluculuk (20 iş günü SLA) veya ham notsuz yapılandırılmış resmî dosya iletimi + **`2547` m. 53/C** ve dış merci süre hatırlatması yapıldı.
- [ ] **Tedbirler:** Gerektiğinde not, tez, görev veya burs için en fazla 90 günlük geçici izleme tedbiri önerildi.
- [ ] **Gün 60 ve 180:** Misilleme kontrol takipleri tamamlandı; risk sinyali varsa yeniden aksiyon açıldı.
- [ ] **Kapanış:** Ham notlar 30 iş günü içinde imha edildi; rapor aktarımı `k >= 10` (birincil + ikincil bastırma) ve `medyan / IQR / P90` kurallarına uygun doğrulandı.

---

## İlgili Proje Belgeleri

- [Bağımsız Kampüs Ombudsmanlığı Tasarım Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md)
- [Örnek Üniversite Yönergesi (Senato Taslağı)](../araclar-ve-sablonlar/ornek-universite-yonergesi.md)
- [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md)
- [Hukuka Uygun Delil, Kayıt ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)
- [Mobbing Başvurularında Başarı ve Başarısızlık Otopsisi](../saha-istihbarati/basvuru-basari-ve-basarisizlik-otopsisi.md)
