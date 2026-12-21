# Bölüm ve Enstitü Pilot Uygulama Kılavuzu (14 Hafta / 1 Akademik Dönem)

![Şeffaf değerlendirme rubriği ve eş-danışmanlık illüstrasyonu](../gorseller/seffaf-degerlendirme-ve-es-danismanlik.jpg)

Bu kılavuz, tek bir **bölümde veya lisansüstü enstitüde** büyük bir yeniden yapılanma ya da ek bütçe gerektirmeden **1 akademik dönemlik (14 hafta)** önleyici şeffaflık ve iklim iyileştirme pilotunun nasıl kurulacağını, ölçüleceğini ve dönem sonunda Senato'ya nasıl raporlanacağını tanımlar.

> [!NOTE]
> Pilot tasarımının temel ilkesi **kişileri denetlemek değil, belirsiz ve kırılgan süreçleri görünür kılmaktır**. Pilot süresince toplanan hiçbir anket veya nabız verisi bireysel performans değerlendirmesi ya da disiplin soruşturması aracı olarak kullanılmaz.

---

## 1. Pilotun Genel Yol Haritası (Hafta 0 – Hafta 14)

```mermaid
flowchart LR
    W0["Hafta 0: Hazırlık ve Kapsam"] --> W1["Hafta 1–2: Rubrik İlanı ve Açık Arşiv"]
    W1 --> W3["Hafta 3–4: Danışman Mutabakatı"]
    W3 --> W7["Hafta 7–8: Dönem Ortası Nabız"]
    W7 --> W12["Hafta 12–13: k >= 10 İklim Ölçümü"]
    W12 --> W14["Hafta 14: iklim_analiz.py ve Kapanış Raporu"]
```

### Pilot Asgari Kapsamı
- **En az 3–5 ders** (tercihen hem zorunlu hem seçmeli / proje ağırlıklı dersler) — [seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md) uygulaması için.
- **Gönüllü lisansüstü danışman–öğrenci çiftleri** (veya enstitü pilotunda ilk yıl/tez başlangıç kohortu) — [danisman-ogrenci-mutabakat-metni.md](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) uygulaması için.
- **1 ortak bölüm/enstitü açık arşivi** — [acik-kaynak-arsiv-protokolu.md](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) standardında.
- **En az 10 (mümkünse her alt birimde 12+) katılımcılık** anonim iklim anketi havuzu — `k >= 10` bastırma kurallarının sağlıklı çalışması için.

---

## 2. Hafta Hafta 14 Haftalık Uygulama Planı

| Zaman Aralığı | Aşama | Somut Eylemler | Sorumlu | Doğrulama Çıktısı |
| :--- | :--- | :--- | :--- | :--- |
| **Hafta 0** | **Hazırlık ve Yetkilendirme** | Pilot kapsamı ve gönüllü ders/danışman listesini belirle. Hukuk/ETİK uyumu için [ornek-universite-yonergesi.md](../araclar-ve-sablonlar/ornek-universite-yonergesi.md) ile çelişmeyen tek sayfalık pilot duyurusunu onayla. Veri toplayacak anket aracında IP, e-posta, öğrenci no ve saat damgası kaydını kapat. `k >= 10` analizini yürütecek **hiyerarşik çıkar çatışması olmayan** 1–2 kişilik analiz sorumlusunu görevlendir. | Bölüm Başkanı / Enstitü Müdürü + Pilot Koordinatörü | İmzalı pilot kapsam notu ve anonim anket test çıktısı |
| **Hafta 1** | **Rubrik ve İtiraz İlanı** | Pilot derslerin izlencelerinde bileşen ağırlıklarını, mazeret/telafi şartlarını, proje/sunum analitik rubriğini, ekip projelerinde bireysel katkı yöntemini ve gerekçeli not itiraz kanalını yazılı ilan et ([seffaf-degerlendirme-rubrigi.md](../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md)). | İlgili öğretim elemanları | LMS'e yüklenmiş eksiksiz ders başı kontrol listeleri |
| **Hafta 2** | **Açık Kaynak Arşiv Kurulumu** | [acik-kaynak-arsiv-protokolu.md](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) dizin yapısıyla (`oryantasyon/`, `dersler/`, `laboratuvar-ve-araclar/`, `proje-ders-cikarimlari/`) arşivi aç. Telif/PII kontrolü yap ve bağlantıyı tüm öğrencilere kapalı mesajlaşma grubu dışı **resmî kurumsal kanalla** duyur. | Arşiv gönüllüleri + Bölüm temsilcisi | Erişime açık, devir takvimli arşiv bağlantısı |
| **Hafta 3–4** | **Danışman–Öğrenci Mutabakatı** | Gönüllü lisansüstü çiftlerle [danisman-ogrenci-mutabakat-metni.md](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) oturumunu tamamla: görüşme sıklığı, geri dönüş SLA'sı, çalışma saatleri/izin sınırları ve varsa eş-danışman / ikinci okuyucu bilgisini yazılılaştır. Enstitüde [es-danismanlik-ve-degisiklik-protokolu.md](../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) kapsamındaki "onay değil bilgilendirme imzası" ilkesini duyur. | Tez danışmanları + Öğrenciler + Enstitü | Taraflarca saklanan (açık depoya yüklenmeyen!) mutabakat sayısı |
| **Hafta 5–6** | **İlk Uygulama ve İletişim Kontrolü** | Pilot derslerdeki ilk ödev/ara çıktıda rubrik geri bildirimini ve mümkün olan yazılılarda **kör okuma** akışını dene. İlk danışmanlık görüşmesi sonrasında en fazla yarım sayfalık kısa yazılı tutanak rutininin çalışıp çalışmadığını kontrol et (içerik **değil**, yalnızca süreç uyumu izlenir). | Pilot Koordinatörü | Kısa süreç uyum özeti (PII yok) |
| **Hafta 7–8** | **Dönem Ortası Nabız (Hızlı Kontrol)** | 3–5 soruluk **tamamen anonim** nabız yoklaması yap: (1) Rubrikler açık ve ulaşılabilir mi? (2) Duyurular kapalı grup dışından paylaşılıyor mu? (3) İtiraz veya danışmanlık destek kanalını biliyor musunuz? (4) Görünür bir darboğaz var mı? Yanıtlar `k >= 10` sağlanmadan alt kırılımda paylaşılmaz. | Bağımsız analiz sorumlusu | 1 sayfalık dönem ortası iyileştirme notu |
| **Hafta 9–11** | **Ara Düzeltme ve İtiraz Akışı** | Dönem ortası nabızda öne çıkan süreç aksaklıklarını (ör. eksik rubrik açıklaması, geciken geri dönüş SLA'sı, arşivde eksik ders rehberi) düzelt. Vize/ara değerlendirme itirazlarında rubrik maddelerine atıflı **yazılı gerekçeli yanıt** standardını işlet. | Bölüm / Enstitü yönetimi + Ders sorumluları | Kapanan süreç aksaklıkları kaydı |
| **Hafta 12–13** | **Dönem Sonu `k >= 10` İklim Ölçümü** | Final haftası yoğunluğundan hemen önce (sınav haftaları dışında) [Anonim Kampüs İklim Anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md)'ni (25 Likert madde + 3 isteğe bağlı açık uçlu soru) en az 10 iş günü açık tut. Katılımı artırmak için sınav/not baskısı yaratmadan tarafsız duyuru ve QR bağlantı kullan. | Bağımsız analiz sorumlusu | Ham anonim CSV (yalnızca analiz sorumlusunda tutulur) |
| **Hafta 14** | **`iklim_analiz.py` Raporu ve Kapanış** | Ham CSV'den PII arındırıldığını doğrula; `iklim_analiz.py` ile Markdown/JSON raporunu üret. Açık uçlu metinlerde yalnızca `k >= 10` kez tekrarlanan temaları anonim özetle. Sonuçları ve bir sonraki dönem ölçekleme önerisini bölüm kurulu ve gerekiyorsa Senato ile paylaş ([senato-sunum-ve-ikna-paketi.md](./senato-sunum-ve-ikna-paketi.md)). | Bağımsız analiz sorumlusu + Bölüm Başkanı | Statik anonim dönem sonu pilot raporu |

> [!IMPORTANT]
> **Hafta 3–4 Gizlilik Uyarısı:** Doldurulmuş [danisman-ogrenci-mutabakat-metni.md](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) belgeleri gerçek ad-soyad ve kurumsal e-posta içerir. Bu belgeler **asla** açık arşivlere, Git depolarına veya herkese açık klasörlere yüklenmez; yalnızca taraflar ve yetkili enstitü birimi tarafından korunaklı ortamda saklanır. Pilot takibinde yalnızca *"X / Y çift mutabakat tamamladı"* şeklinde toplulaştırılmış sayı tutulur.

---

## 3. Dönem Sonu `k >= 10` İklim Ölçümü ve `iklim_analiz.py` Kullanımı

Dönem sonunda toplanan 25 maddelik (`q01`–`q25`, 1–5 Likert) anonim CSV dosyası, sıfır dış bağımlılıklı [iklim_analiz.py](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md) aracıyla işlenir (`pip install` gerekmez, Python 3.10+ standart kütüphanesi yeterlidir).

### 3.1 Komut Örnekleri

Depo kök dizininde **örnek/kurgusal veriyle** test etmek için:

**Windows PowerShell:**

```powershell
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv --min-k 10 --format markdown
```

**macOS / Linux / Bash:**

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py \
  araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv \
  --min-k 10 --format markdown
```

**Makinece okunabilir JSON çıktısı** (dönem sonu arşivi ve Senato özeti için):

```bash
python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/iklim_analiz.py \
  <anonim-pilot-dosyasi.csv> \
  --min-k 10 --format json
```

### 3.2 `k >= 10` Bastırma ve Çıktı Yorumlama Kuralları

1. **Birincil bastırma (`SUPPRESSED_K10`):** Yanıt sayısı `n < 10` olan birim/alt grup ayrı raporlanmaz; skorları ve tam katılımcı sayısı gizlenir.
2. **İkincil (tamamlayıcı) bastırma (`SUPPRESSED_SECONDARY`):** Tam olarak **1 birim** birincil bastırmaya düştüğünde, `TUM_BIRIMLER` toplamından çıkarma yapılarak gizli birimin geri hesaplanmasını önlemek için **en küçük ikinci birim** araç tarafından otomatik bastırılır.
3. **Sadece ortalamaya bakma:** Her boyut (`A`–`E` ve `GENEL`) için **Ortalama** yanında **Standart Sapma (`SD`)**, **Medyan**, **`IQR` (`Q3 - Q1`)**, **`Bottom-2-Box` (`1` veya `2` seçilme yüzdesi)** ve iç tutarlılık için **Cronbach Alfa (`α`)** birlikte yorumlanır. Yüksek `Bottom-2-Box` oranı, ortalama yüksek görünse bile belirli bir alt kümede ciddi sorun sinyali verebilir.
4. **Eylem eşikleri** ([kampus-iklim-anketi.md](../araclar-ve-sablonlar/kampus-iklim-anketi.md)):

| Boyut Ortalaması ($S$) | Risk Düzeyi | Pilot Sonrası Önerilen Adım |
| :---: | :--- | :--- |
| **4.00 – 5.00** | Düşük risk (sağlıklı) | İyi uygulamayı belgele; diğer bölüm/enstitülere yaygınlaştır. |
| **3.00 – 3.99** | Orta / İzleme | İlgili boyutta (rubrik, arşiv, görev adaleti vb.) hedefe yönelik iyileştirme yap; 1 dönem sonra yeniden ölç. |
| **2.00 – 2.99** | Yüksek risk | Bağımsız [ombudsmanlık/destek kanalı](../cozum-tasarimlari/ombudsmanlik-modeli.md) eşliğinde gizli odak grup, prosedür denetimi ve eğitim başlat. |
| **1.00 – 1.99** | Kritik sistemik sinyal | Üst yönetim ve bağımsız kurul müdahalesi, geçici koruyucu tedbirler ve yapısal yeniden tasarım (ör. zorunlu eş-danışmanlık, dış jüri). |

5. **Açık uçlu yanıtlar (`q26`–`q28`):** Ham metinler hiçbir kurula veya öğretim elemanına verilmez. Yalnızca `k >= 10` farklı katılımcıda tekrarlayan yapısal temalar anonim olarak özetlenir; kişi veya laboratuvar tahmin ettiren ayrıntılar çıkarılır.

---

## 4. Başarı Ölçütleri (KPI) Tablosu

> Pilot başarısını değerlendirirken uydurma hedef yüzdeler yerine **başlangıç ölçümü (baseline) → iyileşme yönü / süreç bütünlüğü** izlenir. Kurum isterse kendi başlangıç verisine göre ikinci dönem için sayısal eşikler belirler.

| KPI Alanı | Gösterge Tanımı | Veri Kaynağı / Hesaplama | Sıklık | Hedef Yön / Pilot Eşiği |
| :--- | :--- | :--- | :--- | :--- |
| **Rubrik Şeffaflığı** | Dönem başında eksiksiz kontrol listesi ve rubrik yayımlanan pilot ders oranı | LMS / bölüm koordinasyonu kaydı | Hafta 1 | Pilot kapsamındaki derslerin tamamında ilan |
| **İtiraz Kalitesi** | Süresi içinde ve rubrik maddelerine atıflı **yazılı gerekçeli** yanıtlanan not itirazı oranı | Bölüm sekreteryası anonim süreç özeti (kişi adı olmadan) | Ara ve dönem sonu | Önceki döneme göre artış; muğlak ("yetersiz") yanıtın sıfırlanması |
| **İkinci Okuyucu Kalibrasyonu** | Anlaşmazlık sonrası bağımsız ikinci okuyucuya giden dosya sayısı ve not değişim oranı | Anonim özet tablo (`k >= 10` sağlanmazsa yalnız genel sayı) | Dönem sonu | Kalibrasyon sinyali olarak izleme (ceza aracı değil) |
| **Danışmanlık Mutabakatı** | Yazılı mutabakat tamamlayan ve dönem sonu en az 1 yazılı ilerleme tutanağı düzenleyen gönüllü çift oranı | Enstitü toplulaştırılmış takip çizelgesi (belge içeriği hariç) | Hafta 4 ve Hafta 14 | Gönüllü grupta yüksek tamamlama ve SLA netliği |
| **Danışman Değişikliği Süreç Hızı** | Talep varsa "onay değil bilgilendirme" ilkesiyle sonuçlanma süresi (`<= 15 iş günü` hedefi) | Enstitü anonim süreç kaydı | Talep oldukça | Tıkanan dosya sayısının azalması; 60./180. gün takip planlaması |
| **Açık Arşiv Erişimi** | Güncel rehberi bulunan zorunlu ders sayısı ve devir-teslim sorumlusu tanımlama durumu | Açık arşiv `README.md` ve dizin kontrolü | Hafta 2 ve Hafta 14 | Pilot dönem sonunda ≥ 2 yeni gönüllüye devir hazırlığı |
| **İklim Skoru — Şeffaflık & Güven** | Boyut A (`q01`–`q05`), Boyut D (`q16`–`q20`) ve Boyut E (`q21`–`q25`) ortalama, medyan, `IQR` ve `Bottom-2-Box` değerleri | `iklim_analiz.py` (`--min-k 10`) | Dönem sonu (sonraki dönemlerle kıyas) | Baz ölçümün oluşması; takip dönemlerinde `Bottom-2-Box` düşüşü |
| **Gizlilik & Misilleme Güvencesi** | Gizlilik ihlali, anonimlik şikâyeti veya pilot kaynaklı misilleme bildirimi sayısı | Bağımsız analiz sorumlusu / destek kanalı | Pilot boyunca | **0** gizlilik ihlali |

---

## 5. Risk Azaltma Tablosu

| Risk | Olasılık / Etki | Belirti | Önleyici Kontrol | Müdahale / Eskalasyon |
| :--- | :---: | :--- | :--- | :--- |
| **1. Katılımın `n < 10` kalması** | Orta / Yüksek | Anket kapanışına 3 gün kala yanıt sayısının 10'un altında olması | Süreçte IP/e-posta kapalı olduğunu açıkça duyur; sınav dışı zamanda 10 iş günü pencere aç; küçük alt grupları en baştan bölüm/enstitü düzeyinde birleştir. | Anket süresini 5 iş günü uzat. Yine `n < 10` kalırsa alt birim skorunu **kesinlikle yayımlama**; yalnız katılım darboğazını raporla. |
| **2. İkincil bastırma yoluyla geri hesaplama** | Orta / Yüksek | 1 alt birim bastırıldığı hâlde genel toplamın ve diğer birimlerin açık olması | Raporlamayı manuel Excel yerine doğrudan `iklim_analiz.py --min-k 10` ile üret; 2×2 çapraz tablo gerekiyorsa üst birime birleştir. | Eksik maskeleme şüphesi varsa raporu yayımlamadan durdur; yalnızca `TUM_BIRIMLER` özetini yayınla. |
| **3. Anketin "şikâyet kutusuna" dönüşmesi / kişi hedef gösterme** | Orta / Orta | Açık uçlu metinlerde (`q26`–`q28`) öğretim elemanı veya öğrenci adı yazılması | Soru metinlerine açık uyarı ekle: *"Kişi adı veya kimliği açığa çıkarıcı ayrıntı yazmayın."* Ham metinlere sadece bağımsız analiz ekibi erişsin. | Ad/kimlik içeren kısımları analiz öncesi maskele veya rapordan tamamen çıkar; ciddi ihlal şüphesi varsa resmî yönlendirme bilgilerini genel kanaldan hatırlat. |
| **4. "Fazla bürokrasi / angarya" tepkisi** | Yüksek / Orta | Öğretim elemanlarının rubrik veya mutabakat doldurmaktan çekinmesi | Tüm bölüm yerine **3–5 gönüllü dersle** başla; yarım sayfalık sade şablonlar kullan; eski belgeleri sıfırdan yazmak yerine mevcut izlenceye rubrik eki yap. | Dönem ortası nabızda en çok zaman alan adımı sadeleştir; kazanılan itiraz/tekrar açıklama zamanını paylaş. |
| **5. Misilleme algısı veya güvensizlik** | Düşük–Orta / Yüksek | "Bunu doldurursam notum/tezim etkilenir" kaygısıyla düşük katılım veya kaçınma | Ham veriyi bölüm başkanına/danışmana açma; anketi not ilan döneminden önce uygula; mutabakat veya itiraz sonrası olası değişikliklerde bağımsız ikinci okuyucu güvencesini duyur. | Somut misilleme şüphesi bildirilirse süreci derhâl [ombudsmanlık modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) ilkelerine göre bağımsız üst merciye / destek kanalına yönlendir. |
| **6. Açık arşive telifli veya PII içerikli dosya yüklenmesi** | Orta / Yüksek | İzinsiz sınav kâğıdı, öğrenci numaralı liste veya ad-soyadlı tutanak eklenmesi | Yükleme öncesi kısa telif/PII kontrol listesi uygula; yöneticilik yetkisini tek kişide toplama; her dosya için kaynak/izin notu iste. | İlgili dosyayı derhâl yayından kaldır, sürüm geçmişini temizle ve telif/gizlilik kuralını arşiv `README.md` dosyasında yenile. |
| **7. Dönem sonu devir kopukluğu** | Orta / Orta | Pilot bittikten sonra rubrik ve açık arşivin takip edilmemesi | Hafta 14 kapanış toplantısında bir sonraki dönemin koordinatörünü ve en az 2 arşiv gönüllüsünü yazılı belirle. | Başarılı pratikleri bölüm kalite/akreditasyon öz değerlendirme raporuna ve Senato gündemine bağla. |

---

## 6. Dönem Sonu 1 Sayfalık Kapanış Raporu Şablonu (Özet İskelet)

Pilot sonunda bölüm kurulu veya Senato'ya sunulacak raporda şu 6 başlık yer almalıdır (sıfır PII, `k >= 10` uyumlu):

1. **Pilot Kapsamı:** Pilot birimi, dönem, kapsanan ders sayısı ve gönüllü danışman–öğrenci çift sayısı (yalnızca toplam sayı).
2. **Tamamlanan Süreç Çıktıları:** Rubrik ilan oranı, açık arşiv dizin durumu, dönem ortası nabızda kapatılan aksaklıklar.
3. **İklim Anketi Özeti:** `iklim_analiz.py --min-k 10` çıktısından alınan boyut bazlı Ortalama / `SD` / Medyan / `IQR` / `Bottom-2-Box` / `α` tablosu ve bastırılan birimlerin `SUPPRESSED_K10` / `SUPPRESSED_SECONDARY` notu.
4. **Açık Uçlu Tema Özeti:** Yalnızca `k >= 10` farklı yanıtta tekrarlanan yapısal temalar (ham alıntı yok).
5. **Alınan Dersler ve Risk Kaydı:** Çalışan uygulamalar, sadeleştirilmesi gereken adımlar, varsa gizlilik/süreç notları.
6. **Sonraki Dönem Karar Önerisi:** Devam / düzeltme / fakülte veya üniversite geneline yayılım önerisi (ilgili sunum için bkz. [senato-sunum-ve-ikna-paketi.md](./senato-sunum-ve-ikna-paketi.md)).
