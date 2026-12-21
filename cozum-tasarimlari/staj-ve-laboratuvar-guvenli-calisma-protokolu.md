# Staj, Laboratuvar ve Klinik Güvenli Çalışma Protokolü

![Staj, klinik ve saha köprüsü illüstrasyonu](../gorseller/staj-klinik-ve-saha-koprusu.jpg)

Üniversite laboratuvarları, klinik uygulama alanları ve dış kurum stajları; **sözlü görev tanımları, mesai/nöbet belirsizliği, güvencesiz sigorta/burs statüsü ve üniversite ile ev sahibi kurum arasındaki yetki boşluğu** nedeniyle yüksek güç asimetrisi üretir. Bu protokol, dönem veya rotasyon başında yazılı sınırlar koyarak emeği, güvenliği ve şikâyet hakkını korumayı amaçlar.

| Bilgi | Detay |
| :--- | :--- |
| **Kök Neden Bağlantısı** | **`OA-03`** (kapsam dışı angarya) · **`OA-05`** (burs, laboratuvar ve referans baskısı) · **`ID-01`** (geçici/sözleşmeli statü kırılganlığı) · Staj ve dış kurum yetki boşluğu |
| **Mevzuat Bağlamı** | **`5510 m. 5/b`** (`6676` s. K. proje bursiyerleri — yalnızca kısa vadeli sigorta kolları) · **`2547 m. 46`** (kısmi zamanlı öğrenci: haftalık azami **15 saat**, `4857` kapsamı dışı) · `6331` İSG genel ilkeleri · `2025/3` Genelgesi |
| **İlişkili Protokoller** | [Misilleme Karşıtı İzleme ve Koruma Protokolü](./misilleme-karsiti-izleme-ve-koruma-protokolu.md) · [Ombudsmanlık Modeli](./ombudsmanlik-modeli.md) · [Eş-Danışmanlık ve Değişiklik Protokolü](./es-danismanlik-ve-degisiklik-protokolu.md) · [Topluluk Davranış Kuralları](./topluluk-davranis-kurallari.md) |

---

## 1. İkili Sorumluluk ve Güvenli Çalışma Akışı

```mermaid
flowchart LR
    A["Dönem / Rotasyon Başı Yazılı Belge ve İSG Onayı"] --> B["Çalışma Sınırı: Görev, Mesai, Nöbet ve Erişim"]
    B --> C{"İhlal / Angarya / Erişim Kısıtı Var mı?"}
    C -->|"Hayır"| D["Periyodik Kısa Değerlendirme ve Kredi/Atıf Kapanışı"]
    C -->|"Evet"| E["Yazılı Gerekçe Zorunluluğu ve İkili Başvuru Kanalı"]
    E --> F["Üniversite (Komisyon / Ombudsman) + Ev Sahibi İrtibat"]
    F --> G["Misillemesiz Rotasyon veya Staj Yeri Değişikliği"]
    G --> H["Kredi, Veri ve 60/180 Gün İzleme Koruması"]
```

---

## 2. Dönem / Rotasyon Başı Yazılı Görev–Mesai–Nöbet ve Güvenlik Belgesi (Şablon)

Stajyer, laboratuvar öğrencisi, klinik intörn/stajyer veya proje bursiyeri çalışmaya başlamadan **en geç ilk 3 iş günü içinde** aşağıdaki tek sayfalık belgeyi karşılıklı olarak alır ve bir kopyasını kendi kişisel arşivinde saklar.

> *(Şablon kurgusal/yer tutuculudur; gerçek isim, e-posta, telefon veya TCKN içermez.)*

| Başlık | Yazılı Standart / Örnek Alan | Açıklama ve Koruma Sınırı |
| :--- | :--- | :--- |
| **Birim / Kurum Türü** | `☐ Üniversite Lab   ☐ Klinik / Hastane   ☐ Dış Kurum Stajı   ☐ Proje Bursiyerliği` | Hangi başvuru ve sigorta rejiminin uygulanacağını netleştirir. |
| **Statü ve Sigorta Özeti** | `[Zorunlu Staj / 5510 m. 5/b Bursiyer / 2547 m. 46 Kısmi Zamanlı]` | `5510 m. 5/b` ve `2547 m. 46` kapsamındaki kişilerin işçi sayılmadığı, kısa vadeli sigorta sınırları ve emeklilik primi bulunmadığı açıkça belirtilir. |
| **Kapsam İçi Görevler** | `1. [...]  2. [...]  3. [...]` | Eğitim hedefleri, deney/ölçüm protokolü veya proje iş paketiyle doğrudan ilişkili 3–5 somut görev. |
| **Kapsam Dışı Görevler *(Yasak)*** | *"Kişisel alışveriş/evrak, ticari yan iş, temizlik/kahve servisi, mesai dışı sosyal medya takibi, özel çeviri"* | **`OA-03` önleme:** Bu tür talepler değerlendirme, devam veya referans şartına bağlanamaz. |
| **Haftalık Mesai ve Nöbet Sınırı** | **Haftalık azami:** `[__]` saat *(Kısmi zamanlı `2547 m. 46`: **azami 15 saat**)*<br>**Günlük aralık:** `[09:00–17:00]` · **Nöbet/Vardiya:** `[Yok / Max __ gün/ay, sonrası zorunlu dinlenme]` | Nöbet/ek mesai ancak önceden yazılı onaylı eğitim/klinik takvimde tanımlıysa ve **telafi/dinlenme süresi** veriliyorsa uygulanabilir. |
| **İletişim Kanalı ve Mesai Dışı Kuralı** | Resmî e-posta / LMS / kurum içi görev panosu | Acil İSG/cihaz güvenliği dışında **mesai dışı anlık mesaj ve anında yanıt beklentisi yoktur**. |
| **İSG, Ekipman ve Acil Durum** | `☐ Oryantasyon verildi  ☐ KKD temin edildi  ☐ Acil durum sorumlusu: [Rol/Birim]` | Zorunlu güvenlik eğitimi tamamlanmadan riskli cihaz, kimyasal veya klinik işleme izin verilmez. |
| **Veri, Kod ve Emek Atfı** | `[Proje/Tez Deposu ve CRediT Mutabakat Referansı]` | Üretilen ham veri, kod veya rapor katkısının atıf/yazarlık karşılığı baştan yazılır (`OA-06`). |
| **İkili Başvuru İrtibatları** | **Üniversite:** `[Staj Komisyonu / Ombudsmanlık Resmi Kanalı]`<br>**Ev Sahibi Kurum:** `[Bağımsız İK / Etik İrtibat Rolü]` | Sorun hâlinde ilk muhatap yalnızca doğrudan süpervizör olmak zorunda değildir. |
| **Tarih / Evrak Kayıt No** | `[GG.AA.YYYY]` / `[EBYS veya Kurumsal Sistem No]` | Her iki taraf ve öğrenci/bursiyer birer kopya saklar. |

---

## 3. Erişim ve Burs Kısıtlamasında **Yazılı Gerekçe Zorunluluğu**

Laboratuvar anahtarı, cihaz/yazılım/veri erişimi, nöbet listesi veya proje bursunun kişisel uyum ya da itiraz sonrası keyfi olarak kesilmesini (`OA-05`, `ID-01`, `ID-05`) önlemek için aşağıdaki 4 aşamalı kural uygulanır:

1. **Sözlü kesme yasağı:** Akut iş güvenliği / veri sızıntısı tehlikesi dışındaki hiçbir erişim iptali veya burs kısıtlaması yalnızca sözlü veya mesajlaşma uygulamasıyla uygulanamaz.
2. **Tarihli ve ölçütlü yazılı bildirim:** Kısıtlama kararı en geç **3 iş günü içinde** resmi e-posta / EBYS üzerinden, *(a)* hangi önceden ilan edilmiş kuralın veya iş paketinin ihlal edildiğini, *(b)* somut kanıtı/tarihi ve *(c)* yeniden erişim için gereken objektif şartı belirterek tebliğ edilir.
3. **İtiraz ve bağımsız inceleme hakkı:** Öğrenci/bursiyer **5 iş günü içinde** yazılı itiraz edebilir; itiraz, kısıtlama kararını alan süpervizör dışındaki bağımsız bir kurul/birim (bölüm başkanlığı / dekanlık / [ombudsmanlık](./ombudsmanlik-modeli.md)) tarafından incelenir.
4. **Başvuru bağlantısı varsa *standstill*:** Erişim veya burs kesintisi bir şikâyet/itiraz sonrasında gündeme gelmişse, [Koruyucu Dondurma Kalkanı (*standstill*)](./misilleme-karsiti-izleme-ve-koruma-protokolu.md) doğrudan devreye girer.

---

## 4. Üniversite–Ev Sahibi Kurum İkili Başvuru Kanalı

Dış kurum stajlarında ve hastane/klinik rotasyonlarında en yaygın tıkanıklık *"orası bizim yetkimizde değil"* veya *"üniversiteye söylersen stajın yanar"* çıkmazıdır.

| Kanal | Ne İçin Kullanılır? | Çıkar Çatışması ve Gizlilik Kuralı | Örnek Yanıt SLA'sı |
| :--- | :--- | :--- | :---: |
| **1. Üniversite Kanalı**<br>*(Staj Komisyonu / Dekanlık / Enstitü / Ombudsmanlık)* | Kredi, dönem, devam, burs, akademik değerlendirme ve rotasyon değişikliği kararları | Şikâyet edilen süpervizör/hoca inceleme kuruluna dâhil edilmez; evrak EBYS gizli kaydıyla açılır | İlk alındı: **2 iş günü**<br>Ön değerlendirme: **5 iş günü** |
| **2. Ev Sahibi Kurum Kanalı**<br>*(Bağımsız İK / Etik / İSG İrtibatı)* | Kurum içi çalışma ortamı, İSG ihlali, mesai/nöbet aşımı, ekipman erişimi ve taciz bildirimi | Doğrudan staj sorumlusu dışındaki birime iletilir; misilleme yapılmayacağı protokolle taahhüt edilir | İlk alındı: **2 iş günü**<br>Güvenlik tedbiri: **3 iş günü** |
| **Ortak Koordinasyon Tutanağı** | Her iki tarafı ilgilendiren rotasyon değişikliği veya kurumdan öğrenci çekme kararları | Öğrencinin rızası olmadan ham kişisel notlar/tanık isimleri karşı kurumla paylaşılmaz (*"bilmesi gereken"* ilkesi) | Karar/devir: **10 iş günü** |

---

## 5. Misillemesiz Rotasyon ve Staj Yeri Değişikliği Mekanizması

Öğrencinin/bursiyerin güvensiz bir laboratuvar, klinik veya dış kurumdan **eğitim yılı, kredi veya burs kaybı yaşamadan** ayrılabilmesi için:

1. **Onay/veto değil bilgilendirme:** Mevcut süpervizörün *"imza vermeme"* yetkisi kaldırılır; değişiklik kararı üniversitenin ilgili komisyonu/dekanlığı tarafından nesnel incelemeyle alınır.
2. **Dönem ve saat koruması:** Tamamlanmış geçerli çalışma saatleri ve öğrenme çıktıları, eşdeğer yeni bir laboratuvar/klinik/kuruma aktarılır; öğrenci *"sıfırdan başlatılmaz"*.
3. **Emeğin ve verinin korunması:** Öğrencinin ürettiği özgün veri, analiz, kod veya staj defteri kayıtları yazılı tutanakla belgelenir.
4. **Çıkar çatışması filtresi:** Ayrılınan süpervizör, öğrencinin staj/ders final değerlendirmesinde, savunma jürisinde veya eşdeğerlik onayında yer almaz.
5. **Acil uzaklaştırma ve geçici havuz:** Akut taciz, tehdit veya ağır İSG riskinde öğrenci bekleme süresi olmadan geçici olarak üniversite içi eşdeğer bir laboratuvar/atölye görevine alınır.
6. **60 / 180 gün takip:** Değişiklik sonrası not, referans veya burs süreçlerinde misilleme olup olmadığı [izleme protokolüyle](./misilleme-karsiti-izleme-ve-koruma-protokolu.md) kontrol edilir.

---

## 6. İzlenebilir Göstergeler (KPI)

*(Birim bazlı tüm sonuçlar `k >= 10` ve `SUPPRESSED_SECONDARY` kuralıyla anonim olarak yayımlanır.)*

- Dönem/rotasyon başında **yazılı görev–mesai–nöbet ve güvenlik belgesi** teslim edilen stajyer/bursiyer/lab öğrencisi oranı
- Erişim veya burs kısıtlamalarında **yazılı gerekçe ve itiraz bildirimi** düzenlenen işlem oranı
- İkili başvuru kanalında **SLA içinde** (ilk alındı `<= 2 iş günü`, rotasyon/devir `<= 10 iş günü`) sonuçlanan talep dağılımı (**medyan, `IQR`, `P90`**)
- Kredi veya dönem kaybı **yaşanmadan** tamamlanan güvenli rotasyon/staj yeri değişikliği oranı
- Staj/lab rotasyonu sonrası **60 ve 180. gün** misilleme bildirimi sayısı (`misilleme_bildirimi_sayisi`, `k >= 10`)
- Anonim [Kampüs İklim Anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md) *"Görev, Yük ve Emek Adaleti"* (`q11–q15`) boyut skoru değişimi
