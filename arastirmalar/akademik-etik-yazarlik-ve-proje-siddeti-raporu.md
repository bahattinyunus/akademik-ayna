# Akademik Etik, Haksız Yazarlık ve Proje Şiddeti Risk Raporu

![Akademik etik ve adil yazarlık illüstrasyonu](../gorseller/akademik-etik-ve-adil-yazarlik.jpg)

> [!NOTE]
> **Kapsam, Yöntem ve Hukuki Uyarı:** Bu rapor; yalnızca doğrulanmış birincil mevzuat, resmî etik yönergeler ve uluslararası araştırma dürüstlüğü standartlarına dayanan yapısal bir incelemedir. Doğrulanmamış hiçbir istatistik, yüzde, tahmini vaka sayısı veya hayali kurul/yargı karar numarası içermez. Hiçbir gerçek kişi, ekip, proje veya üniversite hedef alınmamış; kişisel veri (PII) kullanılmamıştır. Belgedeki hukuki ve usule ilişkin açıklamalar genel bilgilendirme amaçlıdır ve avukat değerlendirmesinin yerini tutmaz.

---

## 1. Yönetici Özeti ve Taksonomi Eşleştirmesi

Akademik üretim süreçlerinde güç asimetrisinin en görünür biçimlerinden biri; araştırma tasarımını, veri üretimini, yazılım geliştirmeyi ve ilk taslak yazımını üstlenen erken kariyer araştırmacılarının (lisansüstü öğrenciler, araştırma görevlileri ve proje bursiyerleri) **yazarlık, veri erişimi ve proje emeği üzerinde söz hakkından dışlanmasıdır**. Bu sorun yalnızca bireysel etik ihlal düzeyinde değil; **yürütücü merkezli fon/burs yönetimi**, **yazılı katkı protokollerinin yokluğu**, **çıkar çatışmalı jüri ve değerlendirme süreçleri** ile **geçici/güvencesiz statü** birleştiğinde tekrarlayan bir **proje şiddeti** örüntüsü olarak ortaya çıkar.

Bu rapor, ulusal mevzuat (`2547` sayılı Kanun `m. 53/A`, YÖK/ÜAK *Bilimsel Araştırma ve Yayın Etiği Yönergesi*, TÜBİTAK AYEK düzenlemeleri ve `5846` sayılı FSEK) ile uluslararası standartları (**ICMJE**, **ANSI/NISO CRediT**, **ALLEA 2023**, **COPE**) tek bir uygulama çerçevesinde birleştirir ve depo içindeki ilgili vaka taksonomisi kodlarıyla eşleştirir:

| Taksonomi Kodu | Eksen / Resmî Başlık | Bu Rapor Kapsamındaki Doğrudan Bağlantısı | Başlıca Önleyici / Çözüm Aracı |
| :--- | :--- | :--- | :--- |
| [`OA-06`](../vaka-taksonomisi/ogrenci-akademisyen.md) | **Öğrenci Emeğinin Haksız Sahiplenilmesi** | Öğrencinin ürettiği ham veri, kod, analiz, tasarım veya taslak metnin uygun yazarlık/atıf verilmeden kullanılması; hayalet yazarlık ve tezden çıkan yayınlarda katkı dışlaması. | Proje başı imzalı CRediT protokolü, zaman damgalı ortak depo, Etik Kurul (`m. 53/A`). |
| [`AA-02`](../vaka-taksonomisi/akademisyen-akademisyen.md) | **Jüri ve Değerlendirme Manipülasyonu** | Yükseltme, atama, proje kabul/izleme veya hakemlik jürilerinin çıkar çatışması gözetilmeden kurulması; katkı ve yazarlık uyuşmazlığı yaşayan araştırmacıların değerlendirme raporlarında bilimsel ölçüt dışı gerekçelerle geri plana itilmesi. | Çıkar çatışması beyanı, dış kurum ağırlıklı jüri havuzu, gerekçeli yazılı rubrik. |
| [`AA-03`](../vaka-taksonomisi/akademisyen-akademisyen.md) *(tamamlayıcı)* | **Haksız Yazarlık ve Proje Emeği Gaspı** | Akademik personel ve proje ekipleri arasında katkısız kişilerin hiyerarşik baskıyla yazar listesine eklenmesi (*hediye/onursal/zorlama*) veya fiilen çalışan araştırmacının dışlanması. | [Proje Yazarlık ve Katkı Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md), COPE uyuşmazlık akışı. |
| [`ID-01`](../vaka-taksonomisi/idari-surecler.md) | **Geçici ve Sözleşmeli Statü Kırılganlığı** | TÜBİTAK/BAP proje bursiyerliği (`5510 m. 5/b`) ve süreli/geçici kadroların tek yürütücüye bağlı yenileme koşulları üzerinden itirazın bastırılması, veri/erişim kısıtlaması (`ID-05`) ve yayın ambargosu baskısı. | Çok yıllı/nesnel performans ölçütü, ayrılış devir tutanağı, bağımsız BAP/ombudsmanlık incelemesi. |

> [!IMPORTANT]
> **Taksonomi Ayrım Notu:** `akademik-ayna` kodlamasında [`AA-02`](../vaka-taksonomisi/akademisyen-akademisyen.md) doğrudan *Jüri ve Değerlendirme Manipülasyonu* örüntüsünü; [`AA-03`](../vaka-taksonomisi/akademisyen-akademisyen.md) ise doğrudan *Haksız Yazarlık ve Proje Emeği Gaspı* örüntüsünü tanımlar. Uygulamada bu iki kod sıklıkla birlikte görülür: örneğin yazarlık itirazında bulunan bir araştırmacının, sonraki proje veya kadro değerlendirme jürisinde çıkar çatışmalı üyeler üzerinden cezalandırılması (`AA-02` + `AA-03` + `ID-01`).

---

## 2. Ulusal Mevzuat Çerçevesi

Türkiye'de bilimsel araştırma ve yayın etiği ile eser sahipliği hakları; **disiplin hukuku**, **kurumsal etik yönergeler**, **fon sağlayıcı kurul yönetmelikleri** ve **fikrî mülkiyet hukuku** olmak üzere dört kesişen katmanda düzenlenir.

### 2.1. `2547` Sayılı Yükseköğretim Kanunu `m. 53/A` ve Zorunlu Ön İnceleme

`2547` sayılı Yükseköğretim Kanunu'nun **53/A maddesi**, disiplin soruşturmalarında uyulacak genel esasları düzenler. **Madde 53/A-(b)** bendi uyarınca:

> *"Bilimsel araştırma ve yayın etiğine ilişkin disiplin cezası verilmesini gerektiren fiiller açısından soruşturma başlatılmadan önce bilimsel araştırma ve yayın etiği kurullarınca inceleme yapılması zorunludur."*

Bu hüküm iki temel usul güvencesi doğurur:

1. **Zorunlu ön inceleme şartı:** Haksız yazarlık, intihal, çarpıtma veya sahtecilik gibi bilimsel araştırma ve yayın etiği iddialarında disiplin amiri doğrudan soruşturmacı atayarak klasik disiplin soruşturması başlatamaz; dosya önce yetkili **Bilimsel Araştırma ve Yayın Etiği Kurulu** tarafından incelenir ve ön inceleme kararı/raporu hazırlanır.
2. **İdari yargı denetimi ve zamanaşımı:** Etik kurul incelemesi, yürütülecek disiplin sürecinin zorunlu dayanağıdır. Disiplin soruşturmasına başlama ve ceza verme zamanaşımı süreleri bakımından `2547` sayılı Kanun `m. 53/C` hükümleri ayrıca gözetilmelidir (ayrıntılı süre çizelgesi için bkz. [Mevzuat Özeti](../hukuki-ve-idari-rehber/mevzuat-ozeti.md) ve [Vaka 08](../ornek-vaka-calismalari/vaka-08-haksiz-yazarlik-ve-etik-kurulu.md)).

### 2.2. YÖK ve ÜAK *Bilimsel Araştırma ve Yayın Etiği Yönergesi* (Madde 4)

Yükseköğretim Kurulu (YÖK) ve Üniversitelerarası Kurul (ÜAK) tarafından uygulanan **Bilimsel Araştırma ve Yayın Etiği Yönergesi**'nin **İkinci Bölüm, Madde 4** hükmü; bilimsel araştırma ve yayın etiğine aykırı eylemleri açık bentlerle tanımlar. Proje ve yayın uyuşmazlıklarında sık karıştırılan kavramların ayrımı aşağıda özetlenmiştir:

| Yönerge Bendi | İhlal Türü | Resmî Tanım Çerçevesi (Özet) | Yazarlık / Proje Uyuşmazlığı ile Ayrımı |
| :--- | :--- | :--- | :--- |
| **`m. 4/1-(a)`** | **İntihal** | Başkalarının özgün fikir, metot, veri veya eserlerini bilimsel kurallara uygun atıf yapmadan kısmen ya da tamamen kendi eseri gibi göstermek. | Öğrencinin/bursiyerin rızası ve adı olmaksızın metin veya verisinin alınması, somut olaya göre hem *intihal* hem *haksız yazarlık* boyutuyla değerlendirilebilir. |
| **`m. 4/1-(b)`** | **Sahtecilik (Uydurma)** | Bilimsel araştırmalarda gerçekte var olmayan veya tahrif edilmiş verileri kullanmak. | Katkı/isim uyuşmazlığından farklı olarak doğrudan **verinin varlığını ve gerçekliğini** ilgilendirir. |
| **`m. 4/1-(c)`** | **Çarpıtma** | Araştırma kayıtları veya verilerini tahrif etmek, kullanılmayan cihaz/materyali kullanılmış gibi göstermek, destek alınan kişi/kuruluşların çıkarları doğrultusunda sonuçları şekillendirmek. | Veri bütünlüğüne yöneliktir; yürütücünün *"proje çıktısını olumlu göster"* baskısı bu bent kapsamında ağır risk oluşturur. |
| **`m. 4/1-(ç)`** | **Tekrar Yayım (Mükerrer Yayın)** | Mükerrer yayınları akademik atama ve yükselmelerde ayrı yayınlar olarak sunmak. | Aynı proje/tez çıktısının şeffaf atıf olmadan yeniden yayımlanıp yükselme dosyasına (`AA-02` kesişimi) ayrı eser gibi sunulmasıdır. |
| **`m. 4/1-(d)`** | **Dilimleme** | Bir araştırmanın sonuçlarını bütünlüğünü bozacak şekilde uygun olmayan biçimde parçalara ayırıp birden fazla yayımlayarak atama ve yükselmelerde ayrı yayın olarak sunmak. | Nicel yayın baskısı altında tek veri setinin bölünmesi ve bursiyerlerin her dilimde farklı yazarlık sırasına zorlanmasıyla birleşebilir. |
| **`m. 4/1-(e)`** | **Haksız Yazarlık** | Aktif katkısı olmayan kişileri yazarlara dâhil etmek veya aktif katkısı olanları dâhil etmemek; yazar sıralamasını gerekçesiz ve uygun olmayan biçimde değiştirmek; aktif katkısı olanların isimlerini sonraki baskılarda çıkarmak; aktif katkısı olmadığı hâlde **nüfuzunu kullanarak** ismini yazarlar arasına dâhil ettirmek. | `OA-06` ve `AA-03` örüntülerinin doğrudan ulusal mevzuat karşılığıdır. |
| **`m. 4/2-(a)`** | **Destek Belirtmeme** *(Diğer Etik İhlaller)* | Destek alınarak yürütülen araştırmalar sonucu yapılan yayınlarda destek veren kişi, kurum veya kuruluşlar ile katkılarını belirtmemek. | TÜBİTAK/BAP destekli bir araştırmanın yürütücü veya kurum desteği gizlenerek başka bir ekip adına yayımlanması durumunda gündeme gelir. |

### 2.3. TÜBİTAK Araştırma ve Yayın Etiği Kurulu (AYEK) Süreçleri

TÜBİTAK tarafından desteklenen projeler bakımından kurum içi üniversite etik kurullarına ek olarak **TÜBİTAK Araştırma ve Yayın Etiği Kurulu (AYEK)** devrededir. Yürürlükteki *TÜBİTAK Araştırma ve Yayın Etiği Kurulu Yönetmeliği* çerçevesinde temel esaslar şöyledir:

- **Kapsam:** TÜBİTAK'a önerilen, desteklenen veya sonuçlanan projeler ile diğer destek, teşvik ve ödül faaliyetleri; TÜBİTAK tarafından yayımlanan/yayımlanmak üzere gönderilen yayınlar; ayrıca değerlendirme, izleme ve karar süreçlerinde görev alan hakem, danışman, uzman, editör, panelist, moderatör ve kurul üyelerinin bu görevlerine ilişkin etik ihlal iddiaları AYEK kapsamındadır. *(İnsan ve hayvan deneylerine ilişkin yerel etik kurul onayları ise ayrı izin süreçleridir.)*
- **İnceleme ve savunma hakkı:** Etik ihlal iddiaları ihbar, başvuru veya birim sevki üzerine AYEK gündemine alınır. Hakkında iddia bulunan araştırmacıdan yazılı savunma talep edilir; tebliğ tarihinden itibaren **1 ay (30 gün)** savunma süresi tanınır. Mazeretsiz olarak süresi içinde yanıt verilmemesi hâlinde mevcut bilgi ve belgeler üzerinden inceleme sürdürülür.
- **Tedbir, karar ve yaptırım:** İnceleme sürecinde gerekli görülürse ilgili kişinin yeni proje başvuru veya destekleri geçici olarak durdurulabilir. İhlal tespitinde yaptırım önerisi TÜBİTAK Başkanlığı onayına sunulur; ihlalin türü ve ağırlığına göre (kasıt veya ağır ihmal ölçütüyle) süreli **destek programlarına başvuru yasağı** gibi yaptırımlar uygulanabilir.
- **İtiraz ve yargı yolu:** Tebliğ edilen kararlara karşı yönetmelikte öngörülen süre içinde idari itiraz ve idari yargı (iptal davası) yolları açıktır. Güncel metin ve madde numaraları için daima `tubitak.gov.tr` üzerindeki güncel yönetmelik kontrol edilmelidir.

### 2.4. `5846` Sayılı Fikir ve Sanat Eserleri Kanunu (FSEK) Bağlamı

Bilimsel ve edebi çalışmalar (özgün makale, tez, yazılım/kaynak kodu vb.) eser niteliği taşıdığı ölçüde `5846` sayılı **Fikir ve Sanat Eserleri Kanunu (FSEK)** kapsamında korunur. Etik kurul süreçlerinden bağımsız olarak, özellikle **manevi haklar** yazarlık uyuşmazlıklarında doğrudan ilgilidir:

- **Umuma arz salahiyeti (`FSEK m. 14`):** Eserin kamuya sunulup sunulmayacağına, yayımlanma zamanına ve tarzına münhasıran eser sahibi karar verir; aleniyet kazanmamış içeriğin sahibinin izni dışında açıklanması bu hakkı ihlal edebilir.
- **Adın belirtilmesi salahiyeti (`FSEK m. 15`):** Eserin sahibinin adıyla, müstear adla veya adsız yayımlanmasına karar verme yetkisi eser sahibine aittir. Bir eserin kimin tarafından meydana getirildiği ihtilaflı ise gerçek sahibi, hakkının tespitini mahkemeden talep edebilir.
- **Eserde değişiklik yapılmasını menetme (`FSEK m. 16`):** Eser sahibinin izni olmaksızın eserde veya adında kısaltma, ekleme ve başka değişiklikler yapılamaz; şeref ve itibarı zedeleyen veya eserin niteliğini bozan değişikliklere karşı menetme hakkından sözleşmeyle dahi feragat edilemez.
- **Kişiye bağlılık ve tazminat:** `m. 14–16` kapsamındaki manevi haklar kişiye sıkı sıkıya bağlıdır; mali haklar bir proje veya kurum sözleşmesiyle devredilse bile manevi hakların sahibi eser sahibidir. İhlal hâlinde `FSEK m. 70` çerçevesinde manevi ve maddi tazminat talebi gündeme gelebilir *(somut olayda fikrî mülkiyet hukukçusu değerlendirmesi zorunludur)*.

> [!WARNING]
> **Ham Veri ve Eser Ayrımı:** Ham olgusal veriler veya soyut bilimsel fikirler tek başına her zaman `5846` kapsamında "eser" koruması görmeyebilir; ancak özgün metin taslakları, algoritmik/yazılım kodları, görseller ve özgün derlemeler eser niteliği kazanabilir. Bu nedenle yazarlık ve veri hakları yalnızca FSEK'e bırakılmamalı; proje başında **yazılı protokol + etik standartlar** ile güvenceye alınmalıdır.

---

## 3. Uluslararası Araştırma Dürüstlüğü ve Yazarlık Standartları

Ulusal mevzuat *"hangi eylem ihlaldir?"* sorusunu tanımlarken, uluslararası standartlar *"katkı ve yazarlık nasıl nesnel biçimde belgelenir ve uyuşmazlık nasıl çözülür?"* sorusuna operasyonel yanıt üretir.

### 3.1. ICMJE Dört Yazarlık Ölçütü

*International Committee of Medical Journal Editors* (**ICMJE**) standardına göre bir kişinin yazar olarak listelenmesi, aşağıdaki **4 ölçütün tamamının birlikte** karşılanmasına bağlıdır:

1. **Önemli bilimsel katkı:** Çalışmanın kavramsallaştırılmasına/tasarımına **veya** verilerin elde edilmesi, analizi ya da yorumlanmasına önemli düzeyde katkı sağlamak.
2. **Yazım veya eleştirel gözden geçirme:** İlk taslağı hazırlamak **veya** önemli entelektüel içerik bakımından eleştirel olarak gözden geçirip düzenlemek.
3. **Nihai sürüm onayı:** Yayımlanacak son sürümü okuyarak açıkça onaylamak.
4. **Hesap verebilirlik:** Çalışmanın herhangi bir bölümünün doğruluğu veya bütünlüğüyle ilgili soruların uygun biçimde araştırılıp çözülmesini sağlamada tüm yönleriyle hesap verebilir olmayı kabul etmek.

Tek başına fon sağlama, bölüm/laboratuvar yöneticiliği, ekipman veya mekân tahsisi, rutin teknik destek ya da dil redaksiyonu bu 4 ölçütü karşılamaz; bu katkılar **Teşekkür (*Acknowledgements*)** bölümünde ad ve rol belirtilerek anılır. Tersine, **1. ölçütü** karşılayan her araştırmacıya 2–4. ölçütleri tamamlama fırsatı ve makul süresi tanınmalıdır; bu erişimin engellenerek kişinin listeden çıkarılması açık bir etik ihlaldir.

### 3.2. ANSI/NISO CRediT (Z39.104-2022) — 14 Standart Katkı Rolü

**CRediT** (*Contributor Roles Taxonomy*), yazarlık iddialarını muğlak ünvan veya kıdem hiyerarşisinden çıkarıp doğrulanabilir **14 standart role** böler (uygulama matrisi için bkz. [Proje Yazarlık ve Katkı Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)):

| Kod | Standart Rol | Türkçe Karşılık | Nesnel Kanıt Örneği |
| :---: | :--- | :--- | :--- |
| `R01` | Conceptualization | Kavramsallaştırma | Araştırma sorusu/hipotez notu, tarihli toplantı tutanağı |
| `R02` | Data curation | Veri Derleme / Kürasyon | Veri sözlüğü, temizlik scripti, anonimleştirme kaydı |
| `R03` | Formal analysis | Resmi / Biçimsel Analiz | İstatistiksel/nitel analiz kodu, tekrarlanabilir çıktılar |
| `R04` | Funding acquisition | Fon Sağlama | Proje kabul/bütçe yazısı *(tek başına yazarlık sağlamaz)* |
| `R05` | Investigation | Araştırma / İnceleme | Laboratuvar defteri, saha/deney ölçüm logları |
| `R06` | Methodology | Metodoloji / Yöntem | Protokol belgesi, ön kayıt (OSF vb.), deney tasarımı |
| `R07` | Project administration | Proje Yönetimi | İş paketi takvimi, koordinasyon yazışmaları |
| `R08` | Resources | Kaynaklar | Materyal/donanım/erişim kayıtları *(tek başına yazarlık sağlamaz)* |
| `R09` | Software | Yazılım | Git commit geçmişi, PR/sürüm etiketleri, test çıktıları |
| `R10` | Supervision | Danışmanlık / Denetim | Tarihli tez/proje izleme ve mentorluk tutanakları |
| `R11` | Validation | Doğrulama | Çapraz doğrulama testleri, tekrarlanabilirlik raporları |
| `R12` | Visualization | Görselleştirme | Grafik/tablo üreten kaynak kod veya tasarım dosyaları |
| `R13` | Writing – original draft | Yazım – İlk Taslak | Zaman damgalı ilk tam taslak sürümü |
| `R14` | Writing – review & editing | Yazım – Gözden Geçirme ve Düzenleme | İzlenen değişiklikler, PR yorumları, revizyon kayıtları |

### 3.3. ALLEA (2023) *Avrupa Araştırma Dürüstlüğü Davranış Kodu*

**ALLEA** (*All European Academies*) tarafından güncellenen **2023 Davranış Kodu**'nun **2.7 (*Publication, Dissemination, and Authorship*)** bölümü, özellikle proje ortaklıklarında aşağıdaki ilkeleri belirler:

- **Ortak istişare ve açık onay:** Bir iş birliğindeki tüm ortaklar, araştırma sonuçlarının yayımlanması ve diğer yayım/kullanım biçimleri öncesinde bilgilendirilmeli ve resmî onayları alınmalıdır.
- **Yazarlık ve sıralama mutabakatı:** Yazarlık ICMJE ile uyumlu dört temel kritere dayanmalı ve **yazarlık sıralaması önceden yazılı mutabakatla** belirlenmelidir.
- **Katkı beyanı ve çıkar çatışması şeffaflığı:** Yayınlarda mümkün olduğunca açık bir *Author Contribution Statement* yer almalı; yazar olmayan önemli katkılar *Teşekkür* bölümünde anılmalı; finansal ve finansal olmayan tüm çıkar çatışmaları ile fon kaynakları açıklanmalıdır.
- **Negatif sonuçlar ve düzeltme yükümlülüğü:** Negatif sonuçlar da bilimsel kayıt açısından değerli kabul edilir; yayımlandıktan sonra hata veya usulsüzlük tespit edildiğinde şeffaf ve gerekçeli **düzeltme (*correction*)** veya **geri çekme (*retraction*)** süreçleri gecikmeden işletilmelidir.

### 3.4. COPE Yazarlık Anlaşmazlığı Akış Mantığı

**COPE** (*Committee on Publication Ethics*) akış şemalarının temel ilkesi şudur: **Dergi editörleri hakemlik/soruşturma yargıcı değildir; bilimsel kaydı yönetirler, kişiler arası etik ve istihdam uyuşmazlıklarını ise ilgili kurumlar soruşturur.**

- **Yayın öncesi (*pre-publication*) uyuşmazlık:** Gönderim veya hakemlik aşamasında yazar ekleme, çıkarma, sıra değiştirme veya itiraz ortaya çıkarsa editör **değerlendirme/yayın sürecini askıya alır** ve itiraz edilen kişi dâhil **tüm listelenmiş yazarların yazılı onayını** arar. Uzlaşma yoksa taraflar kurum içi resmî çözüm mercilerine (ör. Bilimsel Araştırma ve Yayın Etiği Kurulu) yönlendirilir.
- **Yayın sonrası (*post-publication*) uyuşmazlık:** Makale yayımlandıktan sonra haksız çıkarma, zorla ekleme veya hayalet yazarlık iddiası doğduğunda editör tek taraflı yazar listesi değişikliği yapmaz; konuyu **yazarların kurumuna** resmî inceleme için sevk eder. Kurum incelemesi sonucunda değişiklik gerekirse **Düzeltme (*Correction/Corrigendum*)**, ağır bilimsel sahtecilik/manipülasyon saptanırsa **Geri Çekme (*Retraction*)** yayımlanır.

---

## 4. Haksız Yazarlık Tipolojisi ve Tez–Yayın Sınırları

| Tür | Uluslararası Terim | Akademik Pratikteki Görünümü | Mevzuat / Standart Karşılığı |
| :--- | :--- | :--- | :--- |
| **Hayalet Yazarlık** | *Ghost authorship* | Veri kürasyonu, analiz, kodlama veya ilk taslak yazımını fiilen yapan öğrenci, araştırma görevlisi, bursiyer veya dış uzmanın adının listeden çıkarılması ya da yalnızca *Teşekkür* bölümüne indirgenmesi. | YÖK Yönergesi `m. 4/1-(e)`, `OA-06`, `AA-03`, ICMJE ihlali. |
| **Hediye Yazarlık** | *Gift authorship* | Anlamlı bilimsel katkısı olmayan bir meslektaşın, arkadaşın veya karşılıklı yayın takası (*mutual citation/authorship ring*) yapılan kişinin listeye eklenmesi. | YÖK Yönergesi `m. 4/1-(e)`, `AA-03`, ALLEA 2.7. |
| **Misafir / Onursal Yazarlık** | *Guest / Honorary authorship* | Bölüm başkanlığı, dekanlık, laboratuvar sahipliği, kıdem veya tek başına fon sağlayıcılık gerekçesiyle aktif katkısı bulunmayan kişilere yazarlık verilmesi. | YÖK Yönergesi `m. 4/1-(e)`, ICMJE 1–4. ölçüt ihlali. |
| **Zorlama Yazarlık** | *Coercive authorship* | Tez onayı, jüri oluşumu, burs yenileme, kadro ilanı veya laboratuvar erişimi üzerinden nüfuz kullanılarak katkısız ismin dayatılması ya da fiilî yazarın sırasının düşürülmesi. | YÖK Yönergesi `m. 4/1-(e)` (*nüfuz kullanarak*), `OA-05`, `AA-03`, `ID-01`. |
| **Sıra Manipülasyonu** | *Author order manipulation* | İlk yazarlık veya sorumlu yazarlık konumunun gerçekleşen entelektüel katkı yerine hiyerarşik/kişisel gerekçelerle gönderim öncesinde tek taraflı değiştirilmesi. | YÖK Yönergesi `m. 4/1-(e)`, COPE *universal consent* ilkesi. |

### Tezden Üretilen Yayınlarda Danışman–Öğrenci Katkı Sınırları

Lisansüstü tezlerden üretilen makale ve bildirilerde **yazarlık hakkı otomatik bir unvan imtiyazı değildir**; katkı esasına dayanır:

- **Öğrencinin konumu:** Tez araştırmasının deney, saha, analiz, yazılım ve ilk taslak yükünü birincil olarak taşıyan öğrenci kural olarak **ilk yazar** adayıdır ve `OA-06` kapsamında hiçbir hâlde yazarlık dışına itilemez.
- **Danışmanın konumu:** Yalnızca idari onay veren veya tezi yalnızca şeklen imzalayan bir danışman otomatik yazarlık hakkı doğurmaz; buna karşılık kavramsallaştırma, yöntem tasarımı, eleştirel revizyon, nihai onay ve bilimsel hesap verebilirlik ölçütlerinin tamamını (ICMJE 4/4) fiilen karşıladığında ortak/son/sorumlu yazar konumunda yer alır.
- **Mezuniyet sonrası belirsizlik riski:** Öğrencinin mezun olması, kurum değiştirmesi veya danışman değiştirmesi hâlinde, henüz yayımlanmamış tez verisi/kodu üzerinde kazanılmış katkı hakkı ortadan kalkmaz; makul süre ve yazılı davetle (ör. bkz. [Proje Yazarlık Protokolü Bölüm 8](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)) öğrenciye 2–4. ölçütleri tamamlama olanağı tanınmalıdır.

---

## 5. TÜBİTAK/BAP Proje Bursiyerlerinde ve Laboratuvarlarda Emek, Veri ve Kod Gasbı Riski

Lisansüstü ve araştırma görevlisi kadrolarına ek olarak **proje bursiyerleri**, yükseköğretim araştırma ekosisteminde hukuki görünürlüğü ve pazarlık gücü en düşük gruplar arasındadır ([ayrıntılı statü analizi](../arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md)):

1. **Tek yürütücüye bağlı burs ve PTS döngüsü:** Kamu destekli proje bursiyerlerinin (TÜBİTAK ARDEB, BAP vb.) sisteme tanımlanması, görev devamlılığı ve çıkış bildirimleri fiilen **proje yürütücüsünün idari tasarrufunda** toplanır. Yenileme veya fesih için nesnel, önceden ilan edilmiş performans ölçütlerinin bulunmaması `ID-01` ve `OA-05` kırılganlığını büyütür.
2. **`5510` sayılı Kanun `m. 5/b` kısa vadeli sigorta bağlamı:** `6676` sayılı Kanun değişikliğiyle `5510` sayılı Kanun `m. 5/b` kapsamına alınan kamu destekli proje bursiyerleri yalnızca **kısa vadeli sigorta kollarına** (iş kazası ve meslek hastalığı) tabidir; iş sözleşmesi kapsamındaki uzun vadeli sigorta ve iş güvencesi rejiminden yararlanamazlar. Bu durum, etik ihlale itiraz etmenin maddi ve kariyer maliyetini ağırlaştırır.
3. **Ham veri ve Git deposu erişiminin kesilmesi (`ID-05`):** Anlaşmazlık doğduğunda ortak bulut klasörü, kurumsal Git deposu veya laboratuvar sunucusu erişiminin yazılı gerekçe ve devir tutanağı olmaksızın kapatılması; hem bursiyerin/öğrencinin **emek kanıtına** ulaşmasını zorlaştırır hem de ICMJE **4. ölçütü (hesap verebilirlik)** ihlal eder.
4. **Yayın ambargosu ve geciktirme baskısı:** Patent, ticari gizlilik veya "yeni proje başvurusu bitene kadar bekle" gibi somut ve yazılı bir sözleşme/gizlilik süresi bulunmayan gerekçelerle öğrencinin tez savunmasının veya makale gönderiminin süresiz ertelenmesi, fiilî bir kariyer kilidine dönüşebilir.

---

## 6. Zaman Damgalı Kanıt Paketleme ve Etik Kurul Başvuru Mimarisi

Haksız yazarlık veya proje emeği gasbı iddiasında en sık ret veya sürünceme nedeni, **soyut şikâyet** ile **doğrulanabilir kanıt zinciri** arasındaki boşluktur. Başvuru öncesi ve sonrasında aşağıdaki **zaman damgalı kanıt paketleme** mimarisi uygulanmalıdır:

```mermaid
flowchart TD
    A["1. Proje Başı Koruma: Yazılı CRediT Mutabakatı ve Ortak Depo"] --> B["2. Süreç İçi Kanıt: Git Commit, Lab Defteri, OSF/Zenodo Ön Kayıt"]
    B --> C["3. Uyuşmazlık Sinyali: Liste Değişikliği / Erişim Kısıtı / Ambargo"]
    C --> D["4. Yazılı Teyit ve Gönderim Durdurma Talebi (Kurumsal E-posta)"]
    D --> E{"Kademe 1-2 Uzlaşma Sağlandı mı?"}
    E -- "Evet" --> F["İmzalı Revize CRediT Tablosu ve Yayın Devamı"]
    E -- "Hayır" --> G["KVKK Denetimli Kanıt Paketi Hazırlığı"]
    G --> H["EBYS Kayıtlı Başvuru: 2547 m. 53/A Etik Kurul (Dilekçe 7)"]
    H --> I{"Kurumsal Kapsam / Fon Türü"}
    I -- "TÜBİTAK Projesi" --> J["TÜBİTAK AYEK İnceleme Yolu"]
    I -- "Dergi Gönderimi Yapıldı" --> K["COPE Çerçevesinde Dergi Editörlüğü Bildirimi"]
    I -- "Usul İhmali / Yanıtsızlık" --> L["YÖK / KDK (6328) / İdari Yargı (İYUK)"]
```

### 6.1. Yüksek İspat Gücüne Sahip Hukuka Uygun Kanıt Türleri

- **Git commit geçmişi ve sürüm etiketleri:** Anonimleştirilmiş veya kişisel erişimli kod/analiz deposunun commit tarihleri, değişiklik farkları (`diff`) ve `pull request` inceleme yorumları (`R03`, `R09`, `R12`).
- **OSF / Zenodo ön kayıt ve zaman damgası:** Yöntem protokolü, veri sözlüğü veya ön baskıların zaman damgalı dijital arşiv kayıtları (`R02`, `R06`). *(Gizli insan verisi veya üçüncü taraf fikrî mülkiyeti açık depoya yüklenmemelidir.)*
- **Laboratuvar defteri ve cihaz kayıtları:** Tarihli, sayfa numaralı ıslak/elektronik deney defterleri ile ölçüm cihazı çıktı zaman damgaları (`R05`).
- **Kurumsal e-posta ve taslak zinciri:** Sözlü kararların *"Bugünkü toplantımızda kararlaştırdığımız üzere..."* biçiminde kurumsal e-postayla teyit edilmesi ve `v1`, `v2` taslak gönderim kayıtları (`R13`, `R14`).
- **EBYS kayıt numaralı evraklar:** Gönderim durdurma, veri erişimi veya etik kurul başvurularının tarih-sayı numaralı teslim kopyaları (`ID-03`, `ID-04`).

### 6.2. KVKK, TCK ve Ret Riski Sınırları

- **Gizli ses/görüntü kaydı riski (`TCK m. 132–134`):** Rıza dışı kayıt almak ve paylaşmak ciddi cezai risk doğurabilir; ayrıntılar için [Delil ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) esas alınmalıdır.
- **Gizli veri/hakem metni ifşası:** İnsan katılımcı verilerini, hakem raporlarını veya gizlilik sözleşmeli proje dosyalarını sosyal medyaya ya da açık Git depolarına yüklemek hem `KVKK` hem etik ihlal doğurur.

### 6.3. Etik Kurul Başvurusu Öncesi Ret Riskini Azaltan Kontrol Listesi

- [ ] Başvuru, **"emeğimi çaldılar"** gibi genel ifadeler yerine **kronolojik olay tablosu** ve **`R01–R14` CRediT rol eşleştirmesi** içeriyor mu?
- [ ] İlgili mevzuat ve talep net mi? (Örn. `2547 sayılı Kanun m. 53/A` kapsamında ön inceleme, YÖK Yönergesi `m. 4/1-(e)` incelemesi ve yayın gönderiminin durdurulması.)
- [ ] Tüm ekler tarih, sürüm ve kısa açıklama ile numaralandırılmış mı? (Ham verinin kendisi yerine ilgili gizlilik sınırını aşmayan özet/hash/üstveri eklenmeli.)
- [ ] Üçüncü kişilerin ve katılımcıların gereksiz kişisel verileri maskelendi mi (`KVKK` veri minimizasyonu)?
- [ ] Başvuru **EBYS evrak kayıt numarası** ile alındı mı ve onaylı kopyası saklandı mı?
- [ ] Fon kaynağı TÜBİTAK ise **AYEK**, yayın dergiye gönderildiyse **COPE** kanalı ve gerekiyorsa `6328` KDK / `4982` bilgi edinme süreleri ayrıca not edildi mi?

---

## 7. Önleyici Bölüm ve Laboratuvar Protokolü

Sorun çıktıktan sonra etik kurula gitmek hem araştırmacının kariyerini yıpratır hem de yayın süreçlerini kilitler. Bölüm, anabilim dalı ve laboratuvar düzeyinde aşağıdaki üç sütunlu önleyici protokol önerilir:

1. **Proje başı yazılı CRediT mutabakatı:** Tez, TÜBİTAK veya BAP çalışması başlarken [Proje Yazarlık, Katkı ve Veri Erişim Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) imzalanır; `veri sonu`, `ilk taslak` ve `gönderim öncesi` olmak üzere üç kilometre taşında güncellenir.
2. **Ayrılış, erişim ve çıkar çatışması hükmü:**
   - Ayrılan, mezun olan veya danışman değiştiren her katılımcı için **Ayrılış Devir Tutanağı** düzenlenir; kazanılmış katkı hakkı korunur.
   - Hiçbir araştırmacının ortak ham veri, analiz kodu ve nihai sürüm erişimi yazılı gerekçe olmadan kapatılamaz.
   - Yazarlık uyuşmazlığı bildiren kişinin tez, burs, ders veya yükseltme değerlendirmesinde (`AA-02` riskini azaltmak üzere) **çıkar çatışması olan kişi jüri veya tekil karar verici olamaz**.
3. **İzlenebilir kurumsal göstergeler (uydurma hedef sayısı olmadan):** Bölüm ve enstitü kalite komisyonları yıllık olarak şu **açık/izlenebilir** göstergeleri raporlar:
   - Aktif araştırma projelerinde ve lisansüstü tezlerde başlangıçta imzalanmış CRediT/mutabakat belgesi bulunma durumu,
   - Ortak sürüm kontrollü veri/kod deposu kullanım durumu,
   - Danışman değişikliği ve yazarlık itirazı başvurularının anonimleştirilmiş **çözüm süresi** (`medyan / IQR / P90` SLA),
   - `k >= 10` bastırma kuralıyla yayımlanan [Kampüs İklim Anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md) içindeki *Görev, Yük ve Emek Adaleti (Boyut C)* puanı ve değişimi.

---

## 8. Depo İçi Çapraz Bağlantılar

- **Doğrudan uygulama şablonu:** [Proje Yazarlık, Katkı ve Veri Erişim Protokolü (CRediT & ICMJE)](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)
- **Resmî başvuru iskeletleri:** [Dilekçe İskeletleri](../araclar-ve-sablonlar/dilekce-iskeletleri.md) *(Dilekçe 7: Bilimsel Araştırma ve Yayın Etiği Kurulu; Dilekçe 8: YÖK/CİMER; Dilekçe 5: KDK; ayrıca `dilekce_uretici.py` CLI aracı)*
- **Kurgusal örnek vaka:** [Vaka 08: Haksız Yazarlık ve Bilimsel Araştırma ve Yayın Etiği Kurulu](../ornek-vaka-calismalari/vaka-08-haksiz-yazarlik-ve-etik-kurulu.md)
- **Erken kariyer ve bursiyer bağlamı:** [Lisansüstü, 50/d–33/a ve Proje Bursiyerleri Raporu](./lisansustu-ve-arastirma-gorevlisi-raporu.md)
- **Delil ve gizlilik sınırları:** [Hukuka Uygun Delil, Kayıt ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)
- **Danışmanlık ve rol rehberleri:** [Eş-Danışmanlık ve Sürtünmesiz Değişiklik Protokolü](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) · [Mevzuat Özeti](../hukuki-ve-idari-rehber/mevzuat-ozeti.md) · [Başvuru Yol Haritası](../hukuki-ve-idari-rehber/basvuru-yol-haritasi.md)

---

## 9. Doğrulanmış Kaynakça ve Mevzuat Dizini

### Ulusal Birincil Mevzuat ve Kurul Düzenlemeleri
- **2547 sayılı Yükseköğretim Kanunu** (`m. 53/A`, özellikle `(b)` bendi zorunlu etik kurul ön incelemesi; `m. 53/C` zamanaşımı) — Mevzuat Bilgi Sistemi: https://www.mevzuat.gov.tr
- **5846 sayılı Fikir ve Sanat Eserleri Kanunu** (`m. 14` umuma arz, `m. 15` adın belirtilmesi ve tespit, `m. 16` eserde değişiklik yapılmasını menetme, `m. 70` tazminat) — https://www.mevzuat.gov.tr
- **5510 sayılı Sosyal Sigortalar ve Genel Sağlık Sigortası Kanunu** (`m. 5/b`, kamu destekli proje bursiyerleri kısa vadeli sigorta kolları) — https://www.mevzuat.gov.tr
- **YÖK / ÜAK *Bilimsel Araştırma ve Yayın Etiği Yönergesi*** (`m. 4/1-(a)-(e)` ve `m. 4/2-(a)`) — https://www.yok.gov.tr · https://www.uak.gov.tr
- **TÜBİTAK *Araştırma ve Yayın Etiği Kurulu (AYEK) Yönetmeliği*** — https://www.tubitak.gov.tr

### Uluslararası Standartlar ve Kılavuzlar
- **ICMJE** (*International Committee of Medical Journal Editors*). *Recommendations for the Conduct, Reporting, Editing, and Publication of Scholarly Work in Medical Journals* (4 yazarlık ölçütü). https://www.icmje.org
- **NISO / CRediT** (*Contributor Roles Taxonomy*, `ANSI/NISO Z39.104-2022`, 14 standart katkı rolü). https://www.niso.org
- **ALLEA** (*All European Academies*) (2023). *The European Code of Conduct for Research Integrity – Revised Edition 2023* (Section 2.7: *Publication, Dissemination, and Authorship*). https://allea.org
- **COPE** (*Committee on Publication Ethics*). *Authorship and contributorship* ve yayın öncesi/sonrası yazarlık anlaşmazlığı akış şemaları. https://publicationethics.org
