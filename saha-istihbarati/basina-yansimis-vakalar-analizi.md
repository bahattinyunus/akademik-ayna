# Basına, TBMM Kayıtlarına ve Meslek Örgütü Açıklamalarına Yansımış Üniversite Mobbing Vakaları: Yapısal Analiz Raporu

> **Metodoloji, Sorumluluk Reddi ve Gizlilik Uyarısı**
>
> - **Amaç ve Kapsam:** Bu rapor, Türkiye'de ulusal basına, Türkiye Büyük Millet Meclisi (TBMM) kayıtlarına, sendika/tabip odası açıklamalarına, Sayıştay denetim bulgularına, Kamu Denetçiliği Kurumu (KDK) tavsiye kararlarına ve idari yargı/Danıştay karar bültenlerine yansımış **doğrulanmış kamuya açık vakaları** kişi hedef göstermeden **yapısal vaka dosyaları** (`VAKA-01`–`VAKA-21`) biçiminde analiz etmek için hazırlanmıştır.
> - **Kişi Hedef Göstermeme İlkesi:** Bu belgede **hiçbir özel şahıs ismi, baş harf, kullanıcı adı, e-posta, telefon numarası, TCKN veya doğrulanmamış bireysel itham** yer almaz. Yargı veya idari makamlarca kesinleştirilmemiş süreçler ile sendika/basın açıklamalarında aktarılan iddialar her vaka kartında açıkça *iddia*, *sendika/meslek örgütü tespiti* veya *resmî karar* ayrımıyla sunulmuştur.
> - **Hukuki Sorumluluk Reddi:** Bu metin yalnızca araştırma, kurumsal farkındalık ve politika tasarımı amaçlıdır; **hukuki danışmanlık, yargısal tespit veya suçlama belgesi yerine geçmez**. İdari/yargısal süreçler için güncel mevzuatın [mevzuat.gov.tr](https://www.mevzuat.gov.tr), [resmigazete.gov.tr](https://www.resmigazete.gov.tr), [ombudsman.gov.tr](https://www.ombudsman.gov.tr) ve yetkili hukukçular üzerinden teyit edilmesi gerekir.
> - **Doğrulama Yöntemi ve Zaman Damgası:** Tüm vaka kartları `21 Aralık 2026` tarihi itibarıyla erişilen kamuya açık kaynak URL'leri ve karar/haber başlıkları üzerinden doğrulanmıştır. Nihai yargı veya soruşturma sonucu açık kaynaklarda teyit edilemeyen dosyalarda bu durum özellikle belirtilmiş, hiçbir varsayım veya kurgu detay eklenmemiştir.

---

## 1. Eksen Kodlama Çerçevesi ve Kapsam

Vaka analizleri, bu deponun anonim taksonomi standardı ([vaka-taksonomisi/README.md](../vaka-taksonomisi/README.md)) ile uyumlu dört ilişki ekseni üzerinden etiketlenmiştir:

| Kod | İlişki Ekseni | Rapor Kapsamındaki Tipik Örnekler |
| :--- | :--- | :--- |
| `OA` | Akademisyen → Öğrenci (Lisans / Lisansüstü) | Tez/etik kurul sürecinin geciktirilmesi, danışmanlık ihmali |
| `AA` | Akademisyen ↔ Akademisyen (Dikey ve Yatay) | Klinik/bölüm içi kıdem baskısı, jüri tarafsızlığı ihlali, istifaya zorlama |
| `AD` | Öğrenci ↔ Öğrenci ve Dijital Ortamlar | Doğrudan bu rapordaki basına yansıyan dosyalarda birincil eksen değildir; kurumsal yansımalar için `ID` ile birlikte izlenir |
| `ID` | İdari Süreçler ve Kurumsal Yapı | `13/b-4` geçici görevlendirme, `50/d` ilişik kesme, vakıf sözleşme feshi, kişiye özel ilan, kulüp/burs kısıtları |

### Kategori ve Doğrulanan Sonuç Özeti (`21` Vaka Dosyası)

| Vaka Grubu | Vaka Kodları | Adet | Kurum Türü Dağılımı | Başlıca Doğrulanan Sonuç Türleri |
| :--- | :--- | :---: | :--- | :--- |
| 1. `2547` m. `13/b-4` Geçici Görevlendirme / "Sürgün" | `VAKA-01` – `VAKA-03` | 3 | 3 Devlet | 2 İdare Mahkemesi iptal/YD, 1 sendika davası ile iptal |
| 2. Asistan Hekim / Tıp Fakültesi Nöbet ve Mobbing | `VAKA-04` – `VAKA-07` | 4 | 4 Devlet / EAH | 1 yönetmelik değişikliği, 1 toplu istifa/kriz bildirimi, 1 yönetici istifası iddiası, 1 ağır kayıp ve yargı/soruşturma talebi |
| 3. `50/d` ve Vakıf Üniversitesi Sözleşme / İşten Çıkarma | `VAKA-08` – `VAKA-11` | 4 | 1 Devlet, 3 Vakıf (genel + tekil) | 1 Danıştay onaması, 1 TBMM soru önergesi + ortak rapor, 2 toplu fesih ve protesto süreci |
| 4. Kadro, Jüri ve Doçentlik / Atanma Engelleme | `VAKA-12` – `VAKA-14` | 3 | 3 Devlet | 2 Danıştay bozma/iptal içtihadı, 1 Sayıştay denetim bulgusu |
| 5. Tez/Danışman Çatışması, Tükenmişlik ve İstifa | `VAKA-15` – `VAKA-16` | 2 | 2 Devlet | 1 KDK tavsiye kararı, 1 istifa + TBMM gündemi |
| 6. Öğrenci, Kulüp ve Burs Kaynaklı Şikâyetler | `VAKA-17` – `VAKA-21` | 5 | 4 Devlet / Kamu, 1 Vakıf | 2 idari yargı iptal/emsal kararı, 3 kulüp kapatma / oda tahliyesi / askıya alma olayı |
| **Toplam** | **`VAKA-01` – `VAKA-21`** | **21** | **17 Devlet/Kamu, 4 Vakıf** | **10 yargı/KDK/Sayıştay tespiti, 1 mevzuat reformu, 10 idari kriz/TBMM/sendika gündemi** |

> [!NOTE]
> `AD` (akran/dijital zorbalık) eksenindeki olayların önemli bölümü adli gizlilik veya bireysel gizlilik kararları nedeniyle ulusal basına anonimleştirilebilir biçimde yansımadığından bu raporda yer almamaktadır. Akademik-akran dijital zorbalık analizi için [akran-ve-dijital-zorbalik-raporu.md](../arastirmalar/akran-ve-dijital-zorbalik-raporu.md) incelenebilir.

---

## 2. Yapısal Vaka Dosyaları

### Bölüm A: `2547` Sayılı Kanun m. `13/b-4` Geçici Görevlendirme / "Sürgün" Vakaları

#### `VAKA-01` — Süre Belirtilmeksizin Uzak Birime `13/b-4` Görevlendirmesi
- **Yıl:** 2026
- **Kurum Türü:** Devlet Üniversitesi
- **Eksen:** `ID` (birincil), `AA` (ikincil risk)
- **Yıldırma Mekanizması:** İdari personel statüsündeki bir yüksekokul sekreterinin, `2547` sayılı Kanun'un `13/b-4` maddesine dayanılarak görev süresine dair herhangi bir sınır belirtilmeksizin görev yerinin değiştirilmesi; işlemin fiilen naklen atama ve kadrodan koparma sonucu doğurması.
- **Kurumsal Tepki:** Rektörlük, `13/b-4` kapsamındaki görevlendirme yetkisine dayanarak işlemi tesis etti; ancak idari yargı sürecinde geçicilik ölçütü ve süre unsuru karşılanmadı.
- **Doğrulanan Sonuç:** **Konya 2. İdare Mahkemesi**, `13/b-4` yetkisinin zorunlu ve *geçici* ihtiyaç hâlleriyle sınırlı olduğuna, süre belirtilmeden yapılan işlemin fiilen naklen atama sonucunu doğuracağına ve telafisi güç zarar oluşturacağına hükmederek **yürütmenin durdurulması** kararı verdi.
- **Çıkarılan Yapısal Ders:** Süresiz `13/b-4` görevlendirmeleri, personel için fiilî yer değiştirme/cezalandırma aracına dönüşmektedir; mevzuatta açık azami süre, nesnel ihtiyaç raporu ve yazılı gerekçe zorunluluğu bulunmalıdır.
- **Kamuya Açık Kaynak URL:** [Türk Eğitim-Sen — `13/b-4`'e Yargı Engeli (09.11.2026)](https://www.turkegitimsen.org.tr/haberler/13b-4e-yargi-engeli)

#### `VAKA-02` — Rıza Dışı 1 Yıllık `13/b-4` Meslek Yüksekokulu Görevlendirmesi
- **Yıl:** 2026
- **Kurum Türü:** Devlet Üniversitesi
- **Eksen:** `ID`
- **Yıldırma Mekanizması:** Personel Daire Başkanlığında bilgisayar işletmeni olarak çalışan bir sendika üyesinin, rızası dışında 1 yıl süreyle Meslek Yüksekokulu Müdürlüğü emrine geçici olarak görevlendirilmesi; idarenin savunmasında soyut "personel ihtiyacı ve tecrübe" ifadelerine dayanması.
- **Kurumsal Tepki:** Rektörlük takdir yetkisinin kapsamını geniş yorumlayarak işlemi savundu.
- **Doğrulanan Sonuç:** **Amasya İdare Mahkemesi** (`2026/343 E., 2026/449 K.`), rektörlerin `13/b-4` kapsamındaki yetkisinin mutlak ve sınırsız olmadığını; somut kamu yararı, hizmet gerekleri ve nesnel ölçütlerle desteklenmeyen işlemin hukuka aykırı olduğunu belirterek görevlendirmeyi **oy birliğiyle iptal etti**.
- **Çıkarılan Yapısal Ders:** "Hizmet gereği" ibaresi tek başına hukuka uygunluk sağlamaz; kurumların görevlendirme öncesinde kadro açığı, iş yükü ve aday seçim ölçütlerini belgeleyen denetlenebilir gerekçe dosyası oluşturması şarttır.
- **Kamuya Açık Kaynak URL:** [Türk Eğitim-Sen — Üniversitelerde `13/b-4` Maddesine Dayanan Keyfi Görevlendirmeye Yargı Engeli (07.10.2026)](https://www.turkegitimsen.org.tr/haberler/universitelerde-13b-4-maddesine-dayanan-keyfi-gorevlendirmeye-yargi-engeli)

#### `VAKA-03` — Üniversite Hastanesi Çalışanlarına Yönelik `13/b-4` "Sürgün" İptali
- **Yıl:** Sendika açıklaması tarihi açık kaynak başlığında yer almamaktadır (güncel kurumsal arşiv kaydı)
- **Kurum Türü:** Devlet Üniversitesi (Uygulama ve Araştırma Hastanesi)
- **Eksen:** `ID` (birincil), `AA` (ikincil)
- **Yıldırma Mekanizması:** Üniversite hastanesi personelinin rızası dışında `13/b-4` maddesi gerekçe gösterilerek farklı birimlere gönderilmesi; sendika açıklamasında uygulamanın tekrarlayan bir cezalandırma ve yıldırma ("sürgün") pratiğine dönüştüğünün belirtilmesi.
- **Kurumsal Tepki:** Yönetim işlemi rektörlük takdir yetkisi kapsamında tesis etti; sendika hukuki süreci başlattı.
- **Doğrulanan Sonuç:** İdari yargı, somut hizmet ihtiyacı ve kamu yararı ortaya konulamadığı gerekçesiyle sendikanın açtığı davada **iptal kararı** verdi.
- **Çıkarılan Yapısal Ders:** Tek bir kurumda `13/b-4` iptallerinin yinelenmesi, bireysel uyuşmazlık değil *kurumsal denetim açığı* işaretidir; mahkemece iptal edilen işlemlerin yıllık şeffaflık raporlarında izlenmesi caydırıcılığı artırır.
- **Kamuya Açık Kaynak URL:** [Genel Sağlık-İş — Üniversite Rektörlüğü `13/b-4` İptal Açıklaması](https://www.genelsaglikis.org.tr/dokuz-eylul-universitesi-rektorunun-bir-surgununu-daha-iptal-ettirdik)

> [!TIP]
> `13/b-4` maddesinin mobbing ve tasfiye aracı olarak kullanılmasına ilişkin komisyon düzeyindeki çerçeve değerlendirmesi TBMM Kadın Erkek Fırsat Eşitliği Komisyonu'nun *İşyerinde Psikolojik Taciz (Mobbing) ve Çözüm Önerileri* raporunda da yer almaktadır: [TBMM KEFEK Rapor No. 6 (PDF)](https://cdn.tbmm.gov.tr/TbmmWeb/IhtisasKomisyonlari/Kefek/komisyon_rapor_no_6.pdf).

---

### Bölüm B: Asistan Hekim / Tıp Fakültesi Nöbet ve Mobbing Vakaları

#### `VAKA-04` — 36 Saatlik Nöbet Sonrası Ölümlü Trafik Kazası ve Yönetmelik Reformu
- **Yıl:** 2021–2022 (Olay: 23 Ekim 2021; Yönetmelik değişikliği: 3 Eylül 2022)
- **Kurum Türü:** Kamu Eğitim ve Araştırma Hastanesi (Tıpta Uzmanlık Eğitimi)
- **Eksen:** `ID` (birincil), `AA` (yapısal çalışma düzeni)
- **Yıldırma Mekanizması:** 36 saate varan kesintisiz nöbet ve uykusuz çalışma düzeni; uzmanlık öğrencilerinin eğitim odaklı kadrolar yerine sağlık hizmeti açığını kapatan iş gücü olarak çalıştırılması ve nöbet ertesi izin hakkının fiilen uygulanmaması.
- **Kurumsal Tepki:** Olay sonrasında Türk Tabipleri Birliği (TTB) Asistan ve Genç Uzman Hekimler Kolu ile tabip odaları ulusal çapta açıklamalar ve hak mücadelesi başlattı.
- **Doğrulanan Sonuç:** **3 Eylül 2022** tarihli *Tıpta ve Diş Hekimliğinde Uzmanlık Eğitimi Yönetmeliği* değişikliğiyle, gece nöbeti tutan uzmanlık öğrencilerinin **ertesi gün sağlık hizmeti sunumunda görev alamayacağı** hükmü ve uyulmaması hâlinde Tıpta Uzmanlık Kurulu (TUK) yaptırımı yürürlüğe girdi. Buna karşın TTB, ücret kesintisi veya eğitim tehdidi üzerinden kuralın yer yer fiilen aşındırıldığı uyarısını sürdürmektedir.
- **Çıkarılan Yapısal Ders:** Yalnızca yönetmelik metni yeterli değildir; nöbet ertesi iznin ücret kesintisiz, anonim denetime açık dijital vardiya kayıtlarıyla izlenmesi gerekir.
- **Kamuya Açık Kaynak URL:** [TTB Asistan ve Genç Uzman Hekimler Kolu — Nöbet Ertesi İzin ve Anma Açıklaması](https://www.ttb.org.tr/kollar/aguh/haber_goster.php?Guid=335fbf10-d108-11f1-a93a-42010a9c0017)

#### `VAKA-05` — Asistan Eylemlerine Destek Sonrası Anabilim Dalı Başkanının İstifaya Zorlanma İddiası
- **Yıl:** 2022 (Eylül 2022)
- **Kurum Türü:** Devlet Üniversitesi (Tıp Fakültesi)
- **Eksen:** `AA` (birincil), `ID` (ikincil)
- **Yıldırma Mekanizması:** Bir anabilim dalı başkanının, asistan hekimlerin çalışma koşullarına yönelik eylem ve hak taleplerine baskı uygulamaması ve destek vermesi sonrasında yönetim baskısıyla istifaya zorlandığı yönündeki iddialar.
- **Kurumsal Tepki:** Klinikteki asistan hekimler alkışlarla dayanışma gösterdi; tabip odası ve TTB birimleri karara karşı açıklamalar yaptı.
- **Doğrulanan Sonuç:** Anabilim dalı başkanı **istifa ederek** görevinden ayrıldı; basın ve meslek örgütleri olayı akademik özerklik ve klinik içi baskı örüntüsü kapsamında gündeme taşıdı. (Disiplin/yargısal bir nihai karar açık kaynakta doğrulanmamıştır.)
- **Çıkarılan Yapısal Ders:** Mobbing yalnızca alt kademedeki asistanlara değil, koruyucu tutum alan orta kademe yöneticilere de yönelebilmektedir; bu nedenle birim dışı bağımsız ihbar ve koruma mekanizması gereklidir.
- **Kamuya Açık Kaynak URL:** [BirGün — Baskı, istifa getirdi (18.09.2022)](https://www.birgun.net/haber/baski-istifa-getirdi-403030)

#### `VAKA-06` — Acil Tıp Anabilim Dalında 1 Yıl İçinde 19 Hekim İstifası
- **Yıl:** 2023–2024 (Basın yansıması: Ocak 2024)
- **Kurum Türü:** Devlet Üniversitesi (Tıp Fakültesi Acil Tıp Anabilim Dalı)
- **Eksen:** `ID` (birincil), `AA` (ikincil)
- **Yıldırma Mekanizması:** Meslek odası ve milletvekili açıklamalarında aktarıldığı üzere; aşırı iş yükü, yönetimsel baskı, mobbing ve liyakatsiz uygulama iddialarının birikmesiyle kitlesel tükenmişlik ve ayrılma dalgası oluşması; ardından doğan kadro açığını kapatmak için geçici görevlendirme tartışmalarının yaşanması.
- **Kurumsal Tepki:** İzmir Tabip Odası ve TBMM temsilcileri krizi kamuoyuna duyurdu; TUS kadrolarında boşluk ve acil servis işleyişinde ciddi aksama bildirildi.
- **Doğrulanan Sonuç:** Kamuya açık haberlere göre 1 yıl içinde **2 öğretim üyesi ve 17 asistan hekim olmak üzere toplam 19 hekim** istifa etti. (İdari soruşturma/yaptırım sonucu açık kaynaklarda teyit edilmemiştir.)
- **Çıkarılan Yapısal Ders:** Bir anabilim dalındaki ani ve yüksek istifa oranı ("turnover" sıçraması), tekil uyumsuzluk değil kritik **erken uyarı göstergesidir**; rektörlük ve YÖK/TUK düzeyinde otomatik bağımsız iklim incelemesi tetiklenmelidir.
- **Kamuya Açık Kaynak URL:** [T24 — DEÜ Tıp Fakültesi acil servisinde 1 yıl içinde 19 istifa](https://t24.com.tr/gundem/deu-tip-fakultesi-acil-servisinde-1-yil-icinde-19-istifa,1149148)

#### `VAKA-07` — Cerrahi Klinik Asistan Hekim Kaybı ve Cezalandırıcı Görevlendirme İddiaları
- **Yıl:** 2024 (Temmuz 2024)
- **Kurum Türü:** Devlet Üniversitesi (Tıp Fakültesi Hastanesi)
- **Eksen:** `AA` / `ID`
- **Yıldırma Mekanizması:** Sendika ve meslek örgütü açıklamalarına yansıyan iddialara göre; cerrahi klinikte görev yapan bir asistan hekimin yoğun baskı ve cezalandırma amaçlı acil servis görevlendirmesine maruz kalması sonrasında yaşamını yitirmesi.
- **Kurumsal Tepki:** Olayın ardından sendikalar ve tabip odaları sorumlular hakkında etkin ve bağımsız soruşturma yürütülmesini ve çalışma koşullarının denetlenmesini talep etti.
- **Doğrulanan Sonuç:** Ağır insan kaybı kamuoyuna yansıdı; **sendika açıklaması ile iddia ve soruşturma talebi kayıt altına alındı**. (Kesinleşmiş adli veya disiplin sonucu bu raporun doğrulama tarihinde açık kaynaklarda teyit edilememiştir.)
- **Çıkarılan Yapısal Ders:** Cezalandırma amaçlı birim kaydırmaları ve yüksek stresli klinik ortamlar, psikososyal güvenlik riskini hayati düzeye taşır; rotasyon ve nöbet kararlarının şeffaf, eşit ve bağımsız psikolojik destek mekanizmasıyla eş zamanlı yürütülmesi zorunludur.
- **Kamuya Açık Kaynak URL:** [ANKA Haber Ajansı — Asistan hekim kaybı ve sendika açıklaması (10.07.2024)](https://ankahaber.net/haber/detay/asistan_doktorun_mobbing_nedeniyle_intihar_ettigi_iddiasi_genel_saglikis_sendikasi_genel_baskani_ugur_sorumlularin_cezalandirilmasini_istiyoruz_187333)

---

### Bölüm C: `50/d` Araştırma Görevlisi ve Vakıf Üniversitesi Sözleşme / İşten Çıkarma Vakaları

#### `VAKA-08` — `50/d` Statüsünde Yatay Geçiş Sonrası Kadro İlişiğinin Kesilmesi
- **Yıl:** 2022 (Haber tarihi: 4 Haziran 2022)
- **Kurum Türü:** Devlet Üniversitesi
- **Eksen:** `ID`
- **Yıldırma Mekanizması (Yapısal Güvencesizlik):** `2547` sayılı Kanun'un `50/d` maddesi kapsamındaki istihdamın lisansüstü öğrencilik statüsüne sıkı biçimde bağlanması nedeniyle, eğitim kurumunu değiştirmek (yatay geçiş) isteyen araştırma görevlisinin aynı anda mesleki kadro güvencesini kaybetmesi.
- **Kurumsal Tepki:** Üniversite, öğrencilik bağının sona erdiği gerekçesiyle kadro ilişiğini kesti; konu idari yargıya ve Danıştay'a taşındı.
- **Doğrulanan Sonuç:** **Danıştay** içtihadına yansıyan uyuşmazlıkta, `50/d` kadrosunun öğrencilikle doğrudan bağlantılı olması nedeniyle yatay geçiş yapan araştırma görevlisinin ilişiğinin kesilmesi **hukuka uygun bulundu**. Öte yandan sendikalar, `50/d` güvencesizliğinin akademik hareketliliği ve itiraz kapasitesini daralttığını vurgulayarak kalıcı kadro reformu talep etmeyi sürdürdü.
- **Çıkarılan Yapısal Ders:** Danışman veya bölümle anlaşmazlık yaşayan bir `50/d` araştırma görevlisi için kurum değiştirme, fiilen *işsiz kalma* anlamına gelebilmektedir; bu yapısal bağımlılık, yıldırma karşısında suskunluk sarmalını besleyen temel etkenlerdendir.
- **Kamuya Açık Kaynak URL:** [Memurlar.net — Yatay geçiş yapan `50/d` araştırma görevlisinin ilişiği kesilmesi (04.06.2022)](https://www.memurlar.net/haber/1028760/yatay-gecis-yapan-50-d-arastirma-gorevlisinin-ilisigi-kesilmesi-hakli-bulundu.html) · [Eğitim Sen — `50/d` Kanun Teklifi Değerlendirmesi](https://www.egitimsen.org.tr/yuksekogretim-basin-aciklamalari/tbmmye-sunulan-kanun-teklifi-50-dli-arastirma-gorevlerinin-sorunlarina-kalici-cozum-uretmeyecektir-2051)

#### `VAKA-09` — Vakıf Üniversitelerinde Dönemsel Toplu İşten Çıkarma Örüntüsü
- **Yıl:** 2024–2026 (1 Ocak 2024 – 8 Temmuz 2026 derlemesi)
- **Kurum Türü:** Vakıf Üniversiteleri (Sektör Geneli)
- **Eksen:** `ID` (birincil), `AA` (ikincil)
- **Yıldırma Mekanizması:** Akademik yıl sonlarında "norm kadro fazlası", "ekonomik daralma", "bölüm kapatma" ve "sözleşme süresinin dolması" gerekçeleriyle belirli süreli sözleşmelerin yenilenmemesi; sendikal örgütlenme veya hak arama girişimlerinde bulunan akademisyenler için güvencesizlik üzerinden caydırıcı iklim yaratılması iddiası.
- **Kurumsal Tepki:** Vakıf üniversitesi yönetimleri kararları mali/idari gerekçelerle savundu; akademisyen dernekleri, sendikalar ve meslek kuruluşları ortak rapor yayımladı ve konu TBMM yazılı soru önergelerine taşındı.
- **Doğrulanan Sonuç:** Basına yansıyan vakalardan derlenen ortak açıklamaya göre bu zaman aralığında **en az 446 akademisyen** işten çıkarıldı; yalnızca 2026 yaz başındaki bir aylık dönemde İstanbul'daki vakıf üniversitelerinde 150'den fazla sözleşmenin yenilenmediği raporlandı.
- **Çıkarılan Yapısal Ders:** Vakıf üniversitelerinde yıllık yenilenen sözleşmeler ve YÖK denetiminin zayıflığı, akademik özgürlük ve iş güvencesini aşındırmaktadır; belirsiz süreli sözleşme güvencesi ve yıllık fesih oranlarının kamuya açık raporlanması temel önlemdir.
- **Kamuya Açık Kaynak URL:** [Bianet — 446 akademisyen işten çıkarıldı (12.07.2026)](https://bianet.org/haber/446-akademisyen-isten-cikarildi-vakif-universitelerinde-ne-oluyor-321420) · [TBMM Yazılı Soru Önergesi (28. Dönem, 4. Yasama Yılı, PDF)](https://cdn.tbmm.gov.tr/KKBSPublicFile/D28/Y4/T7/WebOnergeMetni/04a0511e-29e2-425f-aade-30653fe72b21.pdf)

#### `VAKA-10` — Dönem Sonunda Gerekçesiz ve EBYS Üzerinden Toplu Sözleşme Feshi
- **Yıl:** 2026 (Haziran–Temmuz 2026)
- **Kurum Türü:** Vakıf Üniversitesi (İstanbul)
- **Eksen:** `ID`
- **Yıldırma Mekanizması:** 2025–2026 eğitim-öğretim yılının bitiminde öğretim elemanları ve araştırma görevlilerinin ilişkilerinin önceden yazılı performans/uyarı süreci yürütülmeksizin Elektronik Belge Yönetim Sistemi (EBYS) veya e-posta üzerinden kesilmesi; artan ders yükleri ve liyakat sorunlarıyla birleşen ani güvencesizlik.
- **Kurumsal Tepki:** Akademisyenler kampüs önünde ortak basın açıklamaları düzenleyerek işe iade ve şeffaf gerekçe talep etti.
- **Doğrulanan Sonuç:** Çok sayıda akademisyenin (basın ve akademisyen ağı açıklamalarında yaklaşık 100 kişi olarak aktarılan) iş sözleşmesi sonlandırıldı; mücadele ve hukuki süreçler kamuoyuna taşındı. (Bireysel işe iade davalarının toplu nihai sonuçları açık kaynakta teyit edilmemiştir.)
- **Çıkarılan Yapısal Ders:** Dijital sistemler üzerinden ani ve yüz yüze süreçsiz fesih bildirimleri kurumsal adalet algısını ağır biçimde zedeler; fesih öncesinde nesnel kriter, yazılı bildirim ve itiraz komitesi adımları zorunlu olmalıdır.
- **Kamuya Açık Kaynak URL:** [Evrensel — İşten çıkarılan akademisyenlerden ortak açıklama (22.07.2026)](https://www.evrensel.net/haber/5993196/isten-cikarilan-akademisyenler-universitelerde-piyasalasmaya-karsi-birlikte-mucadele-etmeliyiz)

#### `VAKA-11` — Kadro Daraltma, Yüksek Ders Yükü ve Dijital Mesai Takibi Baskısı
- **Yıl:** 2025 (Haber tarihi: 17 Ekim 2025)
- **Kurum Türü:** Vakıf Üniversitesi (İstanbul)
- **Eksen:** `ID` / `AA`
- **Yıldırma Mekanizması:** Öğrenci ücret artışları ve kontenjan değişimleri gerekçesiyle kadro daraltmasına gidilmesi; kalan öğretim elemanlarına yoğun ders yükü (haberlere yansıyan iddialara göre haftalık 18 saat zorunluluğu), katı mesai/kartlı geçiş takibi ve akademik izin kısıtlamaları uygulanması.
- **Kurumsal Tepki:** Basına ve sendikal tepkilere yansıyan iddialara karşı kurum içi bağımsız bir uzlaşma mekanizması raporlanmadı.
- **Doğrulanan Sonuç:** Akademik personel tasfiyeleri ve çalışma koşullarına yönelik tepkiler ulusal basında haberleştirildi. (Yargısal nihai karar açık kaynakta doğrulanmamıştır.)
- **Çıkarılan Yapısal Ders:** Akademik emeğin fabrika tipi zaman/turnike kontrolü ve aşırı ders yüküyle baskılanması, araştırma üretimini ve kurum sağlığını sistematik olarak bozar; bu durum açıkça psikososyal risk faktörü olarak ölçülmelidir.
- **Kamuya Açık Kaynak URL:** [BirGün — Vakıf üniversitesinde akademik kıyım (17.10.2025)](https://www.birgun.net/haber/istanbul-gelisim-universitesinde-akademik-kiyim-661589)

---

### Bölüm D: Kadro, Jüri veya Doçentlik / Atanma Engelleme Vakaları

#### `VAKA-12` — Alan Dışı Jüri ve Birim Yöneticisinin Dışlanması Nedeniyle Atama İptali
- **Yıl:** 2025 (Danıştay kararı: Aralık 2025; Haber tarihi: 2 Mayıs 2026)
- **Kurum Türü:** Devlet Üniversitesi
- **Eksen:** `AA` (birincil), `ID` (ikincil)
- **Yıldırma Mekanizması:** Havacılık Yönetimi Bölümü doçentlik kadrosu için oluşturulan jüride, ilgili birim yöneticisine yer verilmemesi ve jüri üyelerinin ilan edilen bilim alanıyla doğrudan örtüşmeyen farklı bir alandan (İşletme) seçilmesi suretiyle adayın başvurusunun reddedilmesi.
- **Kurumsal Tepki:** Üniversite yönetimi başka bir adayı kadroya atadı; ilk derece ve bölge idare mahkemeleri ilk aşamada idare lehine ret kararı verdi.
- **Doğrulanan Sonuç:** **Danıştay 8. Dairesi** (`2025/2493 E., 2025/9627 K.`), hem birim yöneticisinin jüride bulunmamasını hem de alan dışı jüri teşkilini hukuka aykırı bularak alt mahkeme kararını **bozdu** ve işlemin iptali yönünde içtihat oluşturdu.
- **Çıkarılan Yapısal Ders:** Akademik kadro jürilerinde uzmanlık alanı uyumsuzluğu, nesnel bilimsel değerlendirmeyi devre dışı bırakır; jüri atamalarında otomatik alan eşleşme doğrulaması ve yazılı gerekçe yayımlanmalıdır.
- **Kamuya Açık Kaynak URL:** [Memurlar.net — Jüri tespitinde Danıştay'dan kritik karar (02.05.2026)](https://www.memurlar.net/haber/1165730/juri-tespitinde-danistay-dan-kritik-karar.html)

#### `VAKA-13` — Jüri Üyesi ile Aday Arasında Ortak Yayın / Çıkar Çatışması Denetimi
- **Yıl:** 2025 (Haber tarihi: 18 Mart 2025)
- **Kurum Türü:** Devlet Üniversitesi
- **Eksen:** `AA` / `ID`
- **Yıldırma Mekanizması:** Akademik kadro değerlendirmesinde, jüride yer alması öngörülen bölüm başkanı veya jüri üyesi ile adaylardan biri arasında geçmiş ortak yayın / akademik iş birliği bulunmasına rağmen tarafsızlık ilkesinin güvence altına alınmaması riski.
- **Kurumsal Tepki:** Uyuşmazlık yargı denetimine taşınarak jüri üyelerinin çıkar çatışması hâlinde çekilme/ikame mekanizması değerlendirildi.
- **Doğrulanan Sonuç:** **Danıştay** içtihadı, sadece puan üstünlüğüne değil jüri teşkilindeki **tarafsızlık ve etik ilkelere** de uyulmasının zorunlu olduğunu; ortak yayın veya çıkar çatışması bulunan zorunlu üyelerin yerine vekâlet edecek başka bir üyenin görevlendirilmesi gerektiğini teyit etti.
- **Çıkarılan Yapısal Ders:** Jüri süreçlerinde çıkar çatışması beyanı ("conflict of interest disclosure") yazılı ve zorunlu olmalıdır; aksi hâlde tüm atama süreci hukuka aykırı hâle gelir ve diğer adaylarda ağır güvensizlik yaratır.
- **Kamuya Açık Kaynak URL:** [Memurlar.net — Bölüm Başkanı Jüri Üyeliğinden Çekilebilir Mi? (18.03.2025)](https://www.memurlar.net/haber/1130209/bolum-baskani-juri-uyeliginden-cekilebilir-mi.html)

#### `VAKA-14` — Sayıştay Raporlarına Yansıyan "Kişiye Özel" Akademik Kadro İlanları
- **Yıl:** 2026 (Haber tarihi: 29 Eylül 2026)
- **Kurum Türü:** Devlet Üniversiteleri (Çoklu Kurum Denetimi)
- **Eksen:** `ID` (birincil), `AA` (ikincil)
- **Yıldırma Mekanizması:** `2547` sayılı Kanun'un öngördüğü "münhasıran bilimsel kaliteyi artırma" şartına aykırı olarak, belirli bir adayın tez konusu, kitabı veya dar sertifikalarıyla birebir örtüşen ek koşullarla kadro ilanı yayımlanması; diğer nitelikli adayların başvuru hakkının fiilen engellenmesi.
- **Kurumsal Tepki:** Birçok ilana yalnızca tarif edilen tek bir adayın başvurduğu ve atandığı belgelendi; YÖK'ün konuya ilişkin uyarı bilgi notuna rağmen benzer ilanlar denetimlere yansıdı.
- **Doğrulanan Sonuç:** **Sayıştay denetim raporları**, söz konusu ilanları mevzuata ve rekabet/eşitlik ilkelerine aykırı bulgu olarak kayda geçirdi; yargısal iptal riskine ve imzacı yetkililer açısından idari/cezai sorumluluk doğabileceğine dikkat çekildi.
- **Çıkarılan Yapısal Ders:** "Adrese teslim" ilanlar, yalnızca dışlanan adaylara değil kurum içi terfi bekleyen liyakatli akademisyenlere de uygulanan *yapısal kariyer engelleme* biçimidir; şeffaf değerlendirme rubriği ([seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md)) ve otomatik metin benzerlik kontrolü uygulanmalıdır.
- **Kamuya Açık Kaynak URL:** [Memurlar.net — Üniversitelerin kişiye özel akademik ilanları Sayıştay'a da takıldı (29.09.2026)](https://www.memurlar.net/haber/1179470/universitelerin-kisiye-ozel-akademik-ilanlari-sayistaya-da-takildi.html)

---

### Bölüm E: Tez / Danışman Çatışması, Ağır Tükenmişlik ve İstifa Vakaları

#### `VAKA-15` — Tez ve Etik Kurul Sürecinin Geciktirilmesi ve Eksik Ön İnceleme
- **Yıl:** 2026 (KDK Kararı: 16 Eylül 2026; Haber tarihi: 18 Eylül 2026)
- **Kurum Türü:** Devlet Üniversitesi (Eğitim Bilimleri Enstitüsü)
- **Eksen:** `OA` (birincil), `ID` (ikincil)
- **Yıldırma Mekanizması:** Tezli yüksek lisans öğrencisinin beyanına göre; eski tez danışmanının etik kurul sürecini başlatmaması ve süreci hareketsiz bırakarak tez ilerlemesini ve eğitim hakkını geciktirmesi (görevi ihmal / akademik mobbing iddiası).
- **Kurumsal Tepki:** Üniversite yönetimi öğrencinin talebi üzerine danışman değişikliğini gerçekleştirdi (Ocak 2026), ancak eski danışman hakkında disiplin soruşturması açılması talebini *şikâyet edilen öğretim üyesinin ifadesi dahi alınmadan* reddetti.
- **Doğrulanan Sonuç:** **KDK (`2026/18490-S.26.25203`)**, ön incelemenin eksik ve yetersiz yürütüldüğünü tespit ederek üniversiteye **tavsiye kararı** verdi ve iddiaların ilgilinin savunması alınarak bütüncül biçimde yeniden incelenmesini önerdi.
- **Çıkarılan Yapısal Ders:** Kurumların "sorunu örtbas etme / danışman değiştirip dosyayı kapatma" pratiği cezasızlık kültürünü besler; ayrıntılı karar bağlamı için bkz. [kdk-ve-tihek-emsal-kararlari.md](../arastirmalar/kdk-ve-tihek-emsal-kararlari.md) ve [es-danismanlik-ve-degisiklik-protokolu.md](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md).
- **Kamuya Açık Kaynak URL:** [Memurlar.net — KDK'den 'tez danışmanı soruşturmadan kurtulamaz' kararı (18.09.2026)](https://www.memurlar.net/haber/1178420/kdk-den-tez-danismani-sorusturmadan-kurtulamaz-karari.html)

#### `VAKA-16` — Sosyoloji Bölümünde Mobbing ve Doktora Engelleme İddiasıyla İstifa
- **Yıl:** 2024 (Basın yansıması: Eylül 2024; TBMM gündemi: Kasım 2024)
- **Kurum Türü:** Devlet Üniversitesi (İzmir — Sosyal ve Beşerî Bilimler Fakültesi)
- **Eksen:** `AA` (birincil), `OA` / `ID` (ikincil)
- **Yıldırma Mekanizması:** Sendika açıklamalarına yansıyan iddialara göre; bir araştırma görevlisinin uzun süreli sistematik mobbinge, doktora eğitiminin engellenmesine, yoğun idari iş yüküne ve mesnetsiz soruşturma baskısına maruz kalması; aynı bölümde başka bir araştırma görevlisinin kadro yenilememe/iş akdi uyuşmazlığıyla karşılaşması.
- **Kurumsal Tepki:** Eğitim-Sen İzmir Üniversiteler Şubesi basın açıklamaları yaparak "korku iklimi" uyarısında bulundu; süreç muhalefet milletvekillerince TBMM gündemine taşındı.
- **Doğrulanan Sonuç:** Araştırma görevlisi **görevinden istifa etti**; vaka hem ulusal basına hem de TBMM soru önergesi/gündemine yansıdı. (Üniversite içi disiplin veya kesinleşmiş yargı kararı açık kaynaklarda teyit edilmemiştir.)
- **Çıkarılan Yapısal Ders:** İstifa, mobbingin "sona erdiği" değil kurumsal kaybın somutlaştığı aşamadır; çıkış görüşmelerinin anonim biçimde İK dışı bir ombudsmanlık birimi tarafından raporlanması ve TBMM düzeyinde şeffaflık takibi gerekir.
- **Kamuya Açık Kaynak URL:** [BirGün — Mobbing, İKÇÜ'yü sardı (27.09.2024)](https://www.birgun.net/haber/mobbing-ikcuyu-sardi-562265) · [İz Gazete — Meclis gündemine taşındı (08.11.2024)](https://www.izgazete.net/meclis-gundemine-tasindi-izmir-katip-celebi-universitesinde-mobbing-iddiasi)

---

### Bölüm F: Öğrenci, Kulüp ve Burs Kaynaklı Basına Yansıyan Şikâyet Olayları

#### `VAKA-17` — 11 Öğrenci Kulübünün Kapatılması / Faaliyetlerinin Askıya Alınması
- **Yıl:** 2025 (Eylül 2025 — 2025–2026 akademik yılı başlangıcı)
- **Kurum Türü:** Devlet Üniversitesi (İstanbul)
- **Eksen:** `ID` (birincil), `OA` (ikincil etki)
- **Yıldırma Mekanizması:** Önceden bildirim yapılmaksızın aralarında kültür-sanat, bilim ve kadın çalışmaları topluluklarının da bulunduğu en az **11 öğrenci kulüp ve topluluğunun** kapatılması veya faaliyetlerinin bir yarıyıl askıya alınması; öğrencilere göre kararın toplumsal hak taleplerine yönelik caydırıcı nitelik taşıması.
- **Kurumsal Tepki:** Üniversite yönetimi kararı *Öğrenci Kulüpleri Yönergesi* ve "tüzük dışı faaliyet" gerekçesine dayandırdı; öğrenciler protesto ve ortak basın açıklamaları yaptı (yerel basında protestolara yönelik disiplin soruşturmaları açıldığı aktarıldı).
- **Doğrulanan Sonuç:** En az 11 kulübün faaliyetleri kesintiye uğradı; süreç öğrenci örgütlenmeleri tarafından kamuoyuna taşındı. (İdari yargıda sonuçlanmış toplu iptal kararı açık kaynakta teyit edilmemiştir.)
- **Çıkarılan Yapısal Ders:** Belirsiz "amaç dışı faaliyet" ifadeleri keyfî kulüp kapatmalarına zemin hazırlar; kapatma öncesinde yazılı uyarı, savunma hakkı ve bağımsız öğrenci-öğretim üyesi değerlendirme kurulu öngörülmelidir.
- **Kamuya Açık Kaynak URL:** [Aposto — YTÜ'de öğrenci kulüpleri kapatıldı (24.09.2025)](https://aposto.com/s/ytude-ogrenci-kulupleri-kapatildi-ogrenciler-ne-diyor)

#### `VAKA-18` — Kampüs İçi Kulüp Odalarının Tahliyesi ve Faaliyet Alanının Daraltılması
- **Yıl:** 2026 (Şubat 2026)
- **Kurum Türü:** Devlet Üniversitesi (İstanbul)
- **Eksen:** `ID`
- **Yıldırma Mekanizması:** Birçok öğrenci kulübü ve spor kurulunun kampüsteki tarihî binada yer alan odalarının güvenlik/kolluk eşliğinde tahliye edilmesi, eşyaların taşınması ve kilitlerin değiştirilmesi; kampüs girişlerinin öğrencilere geçici olarak kapatılması.
- **Kurumsal Tepki:** Yönetim, odaların dersliğe dönüştürüleceğini ve kulüplerin başka yerleşkeye taşınacağını belirtti; öğrenciler, akademisyenler ve mezunlar kararın kampüs içi özerk yaşamı daralttığını belirterek tepki gösterdi.
- **Doğrulanan Sonuç:** Kulüp odaları fiilen boşaltıldı ve kampüs içi öğrenci etkinlik alanlarının daraltılması ulusal basında geniş yankı buldu.
- **Çıkarılan Yapısal Ders:** Mekânsal kararlar (oda tahliyesi, kilit değiştirme), yazılı ve katılımcı müzakere olmaksızın uygulandığında kurumsal güveni ve kampüs iklimini ağır biçimde yıpratır; eşdeğer alan teslimi yapılmadan tahliye uygulanmamalıdır.
- **Kamuya Açık Kaynak URL:** [Bianet — Öğrenci faaliyetlerinden arındırma devam ediyor (15.02.2026)](https://bianet.org/haber/ogrenci-faaliyetlerinden-arindirma-devam-ediyor-316722)

#### `VAKA-19` — Vakıf Üniversitesinde Öğrenci Topluluğu Faaliyetlerinin Askıya Alınması
- **Yıl:** 2026 (Haber tarihi: 23 Kasım 2026)
- **Kurum Türü:** Vakıf Üniversitesi (İstanbul)
- **Eksen:** `ID`
- **Yıldırma Mekanizması:** Öğrenci kulübünün etkinlik başvurularının ve raporlanan atölyelerinin kısıtlanması, ardından kulüp faaliyetlerinin askıya alınması; kampüs içi ifade ve örgütlenme özgürlüğünün idari yönergeler üzerinden daraltılması.
- **Kurumsal Tepki:** Üniversite yönetimi idari askıya alma kararı aldı; hak savunuculuğu ve öğrenci ağları olayı kamuoyuna duyurdu.
- **Doğrulanan Sonuç:** Kulüp faaliyetleri **askıya alındı**. (Olası yargı başvurusu sonucu açık kaynakta doğrulanmamıştır.)
- **Çıkarılan Yapısal Ders:** Vakıf üniversitelerinde de öğrenci topluluğu kısıtlamaları ayrımcılık ve ifade özgürlüğü boyutu taşır; bu nedenle `6701` sayılı Kanun kapsamındaki TİHEK başvuru kanalları ile şeffaf kulüp tüzükleri kritik önemdedir.
- **Kamuya Açık Kaynak URL:** [Bianet — Bilgi Üniversitesi, LGBTİ+ öğrenci kulübünün faaliyetlerini askıya aldı (23.11.2026)](https://bianet.org/haber/bilgi-universitesi-lgbti-ogrenci-kulubunun-faaliyetlerini-askiya-aldi-325667)

#### `VAKA-20` — Kesinleşmiş Mahkûmiyet Olmadan KYK Öğrenim Bursunun Kesilmesi
- **Yıl:** 2022 (İlk derece kararı: 11 Ocak 2022; BİM emsal haberi: 4 Ekim 2022)
- **Kurum Türü:** Devlet Üniversitesi / Gençlik ve Spor Bakanlığı (KYK)
- **Eksen:** `ID`
- **Yıldırma Mekanizması:** Bir üniversite öğrencisinin barışçıl etkinliğe/yürüyüşe katıldığı iddiasıyla gözaltına alınmasının ardından, hakkında kesinleşmiş mahkûmiyet kararı veya üniversiteden uzaklaştırma cezası bulunmadan öğrenim bursunun kesilmesi (ekonomik sindirme riski).
- **Kurumsal Tepki:** İdare, emniyet bildirimine dayanarak bursu sonlandırdı; öğrenci iptal davası açtı.
- **Doğrulanan Sonuç:** **Ankara 23. İdare Mahkemesi** (11 Ocak 2022), kesinleşmiş mahkûmiyet veya okuldan uzaklaştırma cezası olmadan bursun kesilmesini hukuka aykırı bularak işlemi **iptal etti**; **Ankara Bölge İdare Mahkemesi** düzeyindeki emsal kararlar da (Ekim 2022) bu içtihadı pekiştirdi.
- **Çıkarılan Yapısal Ders:** Öğrencilerin barınma ve burs güvenceleri, kesinleşmemiş kolluk bildirimleriyle askıya alındığında orantısız bir ekonomik yıldırma aracına dönüşür; burs iptali yalnızca kesin yargı/disiplin kriterine bağlanmalıdır.
- **Kamuya Açık Kaynak URL:** [Independent Türkçe — Mahkemeden emsal karar: Mahkûmiyet kararı olmadan öğrenim bursu kesilemez](https://www.indyturk.com/node/458451/haber/mahkemeden-emsal-karar-mahk%C3%BBmiyet-karar%C4%B1-olmadan-%C3%B6%C4%9Frenim-bursu-kesilemez) · [Gazete Duvar — Eyleme katıldığı için öğrencinin KYK bursu kesilemez (04.10.2022)](https://www.gazeteduvar.com.tr/mahkemeden-emsal-karar-eyleme-katildigi-icin-ogrencinin-kyk-bursu-kesilemez-haber-1583507)

#### `VAKA-21` — Bildirimsiz Biçimde Karşılıksız Bursun Krediye Çevrilmesi ve Borçlandırma
- **Yıl:** 2018 (Haber tarihi: 28 Temmuz 2018)
- **Kurum Türü:** Devlet Üniversitesi / Gençlik ve Spor Bakanlığı (KYK)
- **Eksen:** `ID`
- **Yıldırma Mekanizması (İdari Usul İhlali):** Üniversiteden gönderilen "başarısız" bildirimi sonrasında öğrencinin karşılıksız bursunun, kendisine önceden hiçbir tebligat yapılmadan geriye dönük öğrenim kredisine çevrilmesi ve adına borç/ödeme emri çıkarılması.
- **Kurumsal Tepki:** Kurum doğrudan borç tahsilatına yöneldi; öğrenci idari yargıda dava açtı.
- **Doğrulanan Sonuç:** **İstanbul 6. İdare Mahkemesi**, bildirim yapılmadan bursun krediye dönüştürülmesinin öğrencinin itiraz hakkını ortadan kaldırdığına ve bilmediği bir borç yükü altına sokulmasının hukuka aykırı olduğuna hükmederek ödeme emrini **iptal etti**.
- **Çıkarılan Yapısal Ders:** Usulsüz tebligat ve sessiz borçlandırma, öğrencinin eğitim hakkı ve ekonomik güvenliği üzerinde ani şok etkisi yaratır; her statü değişikliğinde zaman damgalı dijital tebligat ve açık itiraz süresi zorunludur.
- **Kamuya Açık Kaynak URL:** [Diken — KYK karşılıksız bursu krediye çevirmişti: Mahkeme borcu iptal etti (28.07.2018)](https://www.diken.com.tr/kyk-karsiliksiz-bursu-krediye-cevirmisti-mahkeme-borcu-iptal-etti/)

---

## 3. Çapraz Vaka Örüntü Analizi

İncelenen **21 doğrulanmış yapısal vaka dosyası** birlikte değerlendirildiğinde beş belirgin örüntü öne çıkmaktadır:

1. **İdari Takdir Yetkisinin Araçsallaştırılması (`ID` Ekseninin Baskınlığı):**
   Vakaların tamamında (`21/21` vakada birincil veya ikincil eksen olarak `ID`) bireysel sürtüşmeden çok **mevzuattaki esnek idari yetkilerin** (`2547` m. `13/b-4`, `50/d`, belirli süreli vakıf sözleşmesi, kulüp yönergeleri, burs kesintisi, kadro ek koşulları) geniş ve gerekçesiz kullanılması göze çarpmaktadır.

2. **Güvencesizlik ve Çıkış Maliyetinin Yıldırmayı Beslemesi:**
   `50/d` araştırma görevlileri (`VAKA-08`), vakıf üniversitesi akademisyenleri (`VAKA-09`–`VAKA-11`) ve asistan hekimler (`VAKA-04`–`VAKA-07`) için hak aramanın maliyeti doğrudan **gelir, eğitim veya uzmanlık kaybıdır**. Bu yapısal kırılganlık, şikâyet yerine sessiz tükenişi veya toplu istifayı (`VAKA-06`, `VAKA-16`) tetiklemektedir.

3. **Kurum İçi Soruşturmalarda "Süreç Kapatma" Eğilimi:**
   `VAKA-15` (KDK tavsiye kararı) ve `VAKA-16` örneklerinde görüldüğü üzere, kurum içi mekanizmalar kimi zaman şikâyet edilen kişinin ifadesini dahi almadan dosyayı kapatabilmekte ya da yalnızca danışman/yer değişikliğiyle yapısal sorumluluğu araştırmamaktadır.

4. **Yargı ve Dış Denetimin Etkin Ama Yavaş Olması:**
   İdare mahkemeleri, Danıştay, KDK ve Sayıştay kararları (`VAKA-01`, `VAKA-02`, `VAKA-03`, `VAKA-12`, `VAKA-13`, `VAKA-14`, `VAKA-15`, `VAKA-20`, `VAKA-21`) hukuka aykırılıkları net biçimde saptamaktadır. Ancak iptal kararlarının çoğu aylara veya yıllara yayıldığı için mağdur üzerindeki psikolojik ve kariyer maliyeti yargı zaferiyle tamamen telafi edilememektedir.

5. **Toplu Krizlerin ve Meslek Örgütü Takibinin Görünürlük Etkisi:**
   Münferit vakaların önemli kısmı basına yansımazken; sendika davaları (`Türk Eğitim-Sen`, `Genel Sağlık-İş`, `Eğitim Sen`), meslek odası açıklamaları (`TTB`, tabip odaları), TBMM soru önergeleri ve Sayıştay raporları vakaları görünür kılan başlıca kurumsal kaldıraçlardır.

---

## 4. İlgili Depo Belgeleri ve Önleyici Bağlantılar

- Emsal yargı ve kurul kararlarının teknik özeti: [yargi-kararlari-ve-ictihat-analizi.md](../arastirmalar/yargi-kararlari-ve-ictihat-analizi.md) · [kdk-ve-tihek-emsal-kararlari.md](../arastirmalar/kdk-ve-tihek-emsal-kararlari.md)
- Mevzuat ve başvuru yol haritası: [mevzuat-ozeti.md](../hukuki-ve-idari-rehber/mevzuat-ozeti.md) · [basvuru-yol-haritasi.md](../hukuki-ve-idari-rehber/basvuru-yol-haritasi.md)
- Yapısal çözüm modelleri: [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md) · [seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md) · [es-danismanlik-ve-degisiklik-protokolu.md](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md)
- Hukuka uygun belgeleme: [olay-gunlugu-sablonu.md](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) · [delil-ve-kvkk-rehberi.md](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)
