# Vaka 08: Haksız Yazarlık ve Bilimsel Araştırma ve Yayın Etiği Kurulu (`OA-06` / `AA-03`)

> **1. Hukuki Bilgilendirme Uyarısı:** Bu vaka çalışması **tamamen kurgusal ve anonimdir**; hiçbir gerçek araştırmacıyı, makaleyi, dergiyi, projeyi veya üniversiteyi temsil etmez. Yalnızca eğitim ve süreç farkındalığı amacıyla hazırlanmıştır; **hukuki danışmanlık yerine geçmez**. Yayın etiği ön inceleme ve disiplin zamanaşımı kuralları için güncel [mevzuat.gov.tr](https://www.mevzuat.gov.tr) metinlerini ve ilgili üniversitenin Bilimsel Araştırma ve Yayın Etiği Yönergesini kontrol edin.

---

## 2. Kurgusal Özet ve Zaman Çizelgesi

**Statü ve kurum:** Bir devlet üniversitesinde yüksek lisans öğrencisi / araştırma görevlisi (`Araştırmacı H`).

Bir araştırma projesinde veri kürasyonu, analiz kodu, görselleştirme ve ilk taslağın hazırlanmasını büyük ölçüde `Araştırmacı H` üstlenmiştir. Proje başında yazılı bir **CRediT / ICMJE yazarlık protokolü** imzalanmamıştır. Makale gönderim aşamasına geldiğinde yürütücü, veri ve analizde hiç katkısı bulunmayan bir yöneticiyi yazar listesine eklemiş (**hediye/onursal yazarlık**) ve `Araştırmacı H`'nin adını yazar listesinden çıkararak yalnızca *Teşekkür* bölümünde anacağını sözlü olarak bildirmiştir (**hayalet yazarlık**).

| Tarih (Kurgusal) | Olay Özeti (Yorumsuz) | Kanal / Kayıt Durumu |
| :--- | :--- | :--- |
| `03.02.2026` | Proje başladı; yazılı yazarlık/katkı protokolü yapılmadı. | Sözlü planlama |
| `12.02–20.06.2026` | `Araştırmacı H`, ham veri temizliği, analiz kodu ve şekilleri üretti; ortak Git/bulut deposunda zaman damgalı kayıt oluştu. | Git commit + sürüm geçmişi |
| `08.07.2026` | Makalenin ilk tam taslağı (`v1`) yürütücüye kurumsal e-postayla gönderildi. | Kurumsal e-posta |
| `22.07.2026` | Yürütücü, nihai yazar listesini değiştirip `Araştırmacı H`'yi çıkardığını sözlü olarak bildirdi; ortak depoya erişim kısıtlandı. | Yüz yüze + erişim kaybı |
| `24.07.2026` | `Araştırmacı H`, **İletişim Şablonu #8** mantığıyla yazılı katkı/CRediT tablosu göndererek gönderimin durdurulmasını istedi. | Kurumsal e-posta |
| `04.08.2026` | Olumlu yanıt alınamayınca **Dilekçe İskeleti 7** ile Rektörlüğe (`Bilimsel Araştırma ve Yayın Etiği Kurulu` ön incelemesi) başvuruldu. | EBYS (evrak kayıt numaralı) |

---

## 3. Örüntü Kodları ve Kök Nedenler

- **`OA-06` — Öğrenci Emeğinin Haksız Sahiplenilmesi:** Öğrencinin ürettiği veri, kod veya taslağın uygun yazarlık/atıf verilmeden kullanılması (bkz. [ogrenci-akademisyen.md](../vaka-taksonomisi/ogrenci-akademisyen.md)).
- **`AA-03` — Haksız Yazarlık ve Proje Emeği Gaspı:** Katkısız kişilerin hiyerarşik baskıyla yazar listesine eklenmesi ve fiilî araştırmacının çıkarılması (bkz. [akademisyen-akademisyen.md](../vaka-taksonomisi/akademisyen-akademisyen.md)).
- **Kök neden bağlantıları:**
  - *Makro:* [Nicel yayın baskısı](../kok-neden-analizi/makro-yapisal-faktorler.md) (yüksek yayın rekabeti), şeffaflık boşluğu (katkı kaydının tutulmaması).
  - *Mikro:* [Bilgi asimetrisi ve geleneksel otorite anlayışı](../kok-neden-analizi/mikro-davranissal-faktorler.md) ("fon/lab sahibiyim" söyleminin ICMJE ölçütlerinin önüne konulması).

---

## 4. Adım Adım Ne Yapılmalı?

### Adım 1: Olay Günlüğü ve Zaman Damgalı Katkı Kanıtı Oluşturun
Özel cihazınızda [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) ile kayıt tutarken, kendi katkı sunduğunuz kod/taslak sürümlerinin zaman damgalı yedeğini (KVKK/etik kurul gizlilik sınırlarına uyarak) koruyun:

```text
Kayıt No: 008 (kurgusal/anonim örnek)
Tarih ve Saat: 22.07.2026 / 16:10
Konum / Kanal: Proje çalışma odası (yüz yüze) + ortak depo erişim kontrolü
Bağlam: 08.07.2026 tarihli makale taslağı v1 gönderiminden 14 gün sonra
Somut Gözlem: Yürütücü, makaleyi [Yönetici Rolü]'nün adıyla göndereceğini ve
benim adımı yalnızca Teşekkür bölümüne yazacağını söyledi. Aynı gün akşam
saatlerinde ortak proje klasörüne düzenleme erişimimin kapandığını gördüm.
Kanıt İzi: 12.02–20.06.2026 Git commit kayıtları; 08.07.2026 taslak e-postası;
CRediT eşleştirmesine göre R02 (Data curation), R03 (Formal analysis),
R12 (Visualization) ve R13 (Writing – original draft) kanıtları.
Etki ve Tekrar: Emeğin yazarlık hakkı ve ham veri erişimi engellendi
(OA-06 / AA-03).
```

### Adım 2: Gönderimin Durdurulması ve Katkı Netleştirme E-postası
[Proje Yazarlık ve Katkı Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) ve [İletişim Şablonu #8](../araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md) doğrultusunda:

```text
Kime: ad.soyad@ornek.edu.tr
Konu: [Çalışma Başlığı] — Yazarlık Listesi, CRediT Katkı Dökümü ve Gönderim Süreci

Sayın [Unvan],

22.07.2026 tarihli görüşmemizde [Çalışma Başlığı] makalesinin yazarlık
listesinin güncellendiği ve adımın yalnızca Teşekkür bölümünde yer alacağı
tarafıma sözlü olarak bildirildi. Ayrıca aynı gün ortak proje deposundaki
erişimimin kısıtlandığını fark ettim.

ICMJE 4 yazarlık ölçütü ve CRediT rolleri doğrultusunda;
- Veri kürasyonu (R02), biçimsel analiz (R03), görselleştirme (R12) ve ilk
  tam taslağın hazırlanması (R13) katkılarım zaman damgalı kayıtlarla ve
  08.07.2026 tarihli e-postamla sabittir.
- Uyuşmazlık açıklığa kavuşana kadar makale gönderiminin bekletilmesini ve
  nihai sürüm ile ham verilere erişimimin sürdürülmesini rica ederim.

Katkı dağılımını ortak toplantıda veya yazılı olarak değerlendirmeye hazırım.
Geri dönüşünüzü bekliyorum.

Saygılarımla,
[Araştırmacı Ad Soyad]
ad.soyad@ornek.edu.tr
```

### Adım 3: Kademeli Çözüm, Dilekçe 7 ve Yetkili Merciler
[Proje Yazarlık ve Katkı Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) içindeki 4 kademe uygulanır:
1. **Kademe 1 — Yazılı ve kanıta dayalı müzakere:** CRediT kanıtları paylaşılarak (örnek protokol hedefi: `10 iş günü`) çözüm aranır.
2. **Kademe 2 — Eş-danışman / bağımsız arabulucu:** Uzlaşma yoksa çıkar çatışması olmayan eş-danışman veya ombudsmanlık ofisi devreye alınır.
3. **Kademe 3 — Etik kurul ön incelemesi (`2547` m. `53/A`):** **Kullanılacak dilekçe:** [Dilekçe İskeleti 7 — Bilimsel Araştırma ve Yayın Etiği Kurulu Başvuru İskeleti](../araclar-ve-sablonlar/dilekce-iskeletleri.md) (EBYS kayıt numaralı; **ön inceleme zorunludur**). Eklerine çalışma kopyası, kronolojik katkı tablosu, sürüm/Git zaman damgaları ve yazışmalar konur.
4. **Kademe 4 — Üst etik/yönetim ve dergi süreci:** Kurum içi süreç yetersiz kalırsa **YÖK / CİMER** ([Dilekçe 8](../araclar-ve-sablonlar/dilekce-iskeletleri.md)), devlet üniversitesi için usul eksikliği varsa **KDK** ([Dilekçe 5](../araclar-ve-sablonlar/dilekce-iskeletleri.md)) ve makale gönderildiyse dergi editörlüğüne (uluslararası **COPE** yazarlık uyuşmazlığı kılavuzları uyarınca) başvuru değerlendirilir.

---

## 5. Kritik Süreler Tablosu

| Süre / Eşik | Tür | Dayanak / Kaynak | Uygulama Notu |
| :--- | :--- | :--- | :--- |
| **10 iş günü** *(gönderim öncesi gözden geçirme ve Kademe 1 müzakere)* | Örnek protokol hedefi | [Proje Yazarlık Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) | Yasal hak düşürücü süre değildir; uyuşmazlık hâlinde gönderimin durdurulması önerilir. |
| **14 iş günü arayla 2 bildirim** *(ayrılan katılımcıya ulaşma)* | Örnek protokol hedefi | [Proje Yazarlık Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) | Mezuniyet veya danışman değişikliği hâlinde eski katılımcının hakkını koruma kuralı. |
| **1 ay** *(uyarma/kınama/kesme/kademe)* · **6 ay** *(meslekten/kamu görevinden çıkarma)* | Yasal süre | `2547` sayılı Kanun `m. 53/C` | Disiplin soruşturmasına başlama zamanaşımı. Fiil tarihinden itibaren genel zamanaşımı **2 yıl** (meslekten çıkarmada **6 yıl**). *(`m. 53/A` kapsamında etik kurul ön incelemesi zorunludur.)* |
| **30 gün** *(zımni ret)* / **60 gün** *(iptal davası)* | Yasal süre | `İYUK` (`7331` s.K. / `m. 7`) | Etik kurul/idare işlemine veya yanıtsızlığa karşı başvuru çerçevesi. |
| **6 ay** *(KDK başvurusu)* | Yasal süre | `6328` sayılı Kanun `m. 17` | Devlet üniversitesinde etik ön inceleme sürecinde açık usul/ihmal hatası varsa (dava açılmamışsa). |

---

## 6. Sık Yapılan Hatalar (Otopsi Raporuna Bağlı)

1. **Hata #1 — Katkı ve Taslak Kayıtlarını Kurumsal/Tarihli Tutmamak:** Proje başında yazılı protokol olmaması ve tüm dosyaların yalnızca yürütücünün kişisel bilgisayarında bulunması ispat gücünü düşürür.
2. **Hata #7 — Somut CRediT Dökümü Yerine Soyut Şikâyet:** *"Emeğimi çaldılar"* demek yerine **tarihli sürüm geçmişi, kod/veri kayıtları ve `R01–R14` rol eşleştirmesi** sunulmalıdır.
3. **Hata #10 — Gizli Veri veya Hakem Metnini Açık Ortamda İfşa Etmek:** Yayınlanmamış ham veriyi, insan katılımcı bilgisini veya üçüncü kişi e-postalarını sosyal medyaya/açık Git reposuna yüklemek `KVKK` ve etik gizlilik ihlali doğurur.

---

## 7. Çözüm Tasarımı Bağlantıları

- [Proje Yazarlık, Katkı ve Veri Erişim Protokolü (CRediT & ICMJE)](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md)
- [Danışman–Öğrenci Çalışma ve Beklenti Mutabakatı](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) (Bölüm 7: veri, kod ve yazarlık)
- [Eş-Danışmanlık ve Sürtünmesiz Değişiklik Protokolü](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) (ayrılışta emeğin korunması)
- [Lisansüstü ve Araştırma Görevlisi Rehberi](../rol-rehberleri/lisansustu-ve-arastirma-gorevlisi-rehberi.md)

---

## 8. Eğitim / Atölye İçin 4 Tartışma Sorusu

1. Tek başına fon sağlama, laboratuvar alanı sunma veya bölüm yöneticiliği neden **ICMJE 4 yazarlık ölçütüne** göre yazarlık hakkı doğurmaz?
2. Proje **daha ilk hafta** [CRediT/ICMJE protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) imzalanmış olsaydı, `22.07.2026` tarihinde yaşanan kriz nasıl önlenirdi?
3. `Araştırmacı H`'nin ortak proje deposuna erişiminin kapatılması, **ICMJE 4. ölçütü (hesap verebilirlik)** açısından neden ayrı bir etik ihlal oluşturur?
4. Aynı araştırmacı bir sonraki dönem danışman değiştirmek zorunda kalırsa **Ayrılış Devir Tutanağı** hangi üç somut bilgiyi sabitlemelidir?
