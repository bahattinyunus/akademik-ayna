# Öğrenci Kulübü, Proje Takımı ve Laboratuvar Grubu Kurulum Kiti

Bu uygulama rehberi; öğrenci kulüpleri, yarışma/proje takımları ve laboratuvar gruplarının devrecilik, kaynak tekeli, dijital hedef gösterme ve keyfî görev dağılımını (`AD-01`, `AD-02`, `AD-03`, `AD-04`, `OA-03`) önlemek amacıyla **7 günde** temel güven ve şeffaflık altyapısını kurması için hazırlanmış operasyonel bir kittir.

> **Kapsam ve Gizlilik Notu:** Bu belge yalnızca gönüllü topluluk yönetişimi ve önleyici iklim tasarımı sunar; disiplin cezası veya hukuki mütalaa yerine geçmez. Metindeki tüm şablonlar yer tutucu niteliğindedir; gerçek kişi, öğrenci numarası, ekran görüntüsü veya kişisel veri (PII) içermez.

---

## 1. Hızlı Kurulum Özeti: 7 Günlük Plan

| Gün | Aşama ve Somut Aksiyon | Sorumlu Rol | Çıktı (Doğrulanabilir Teslim) |
| :--- | :--- | :--- | :--- |
| **Gün 1** | [Davranış Kuralları](../cozum-tasarimlari/topluluk-davranis-kurallari.md) şablonunu topluluk/takım tüzüğüne uyarla; kapsam, kademeli yanıt ve yönetim çekilme maddelerini ekle. | Topluluk Başkanı / Takım Kaptanı + 1 Yönetim Dışı Üye | Tarihli ve sürümlü `davranis-kurallari.md` taslağı (genel onay gündemine hazır). |
| **Gün 2** | **Yönetim kurulu dışı** en az 1 (toplamda en az 2) güvenilir iletişim kişisi seç; görev sınırlarını, gizlilik ilkesini ve çıkar çatışmasında çekilme kuralını yazılılaştır. | Tüm Üyeler (oylama/mutabakat) + Akademik Danışman bilgilendirmesi | İsim/rol ve güvenli iletişim kanalı yazılı tek sayfalık duyuru metni. |
| **Gün 3** | Tüm dijital kanalları (mesajlaşma, e-posta, Git deposu, ortak sürücü) envantere al; dijital kanal kurallarını ve mesai/sınav haftası iletişim sınırlarını belirle. | İletişim / Medya Sorumlusu + Depo Yöneticisi | Sabitlenmiş dijital kanal kural kartı ve açık yetki listesi (kim hangi kanala yönetici?). |
| **Gün 4** | [Açık Kaynak Arşiv Protokolü](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) yapısına uygun sürüm kontrollü depoyu başlat; `README.md`, oryantasyon özeti ve ilk telifsiz/izinsiz veri içermeyen rehberleri yükle. | Arşiv Bakım Gönüllüleri (en az 2 kişi) | Erişimi "sadece kapalı grup" şartına bağlı olmayan, herkese/tüm üyelere açık arşiv bağlantısı. |
| **Gün 5** | Akademik yıl bazlı görev devir-teslim takvimini, yönetici yetki devri listesini ve açık karar kayıt klasörünü oluştur (tek kişide kilitlenmeyi önle). | Genel Sekreter + Bölüm/Alan Koordinatörleri | 12 aylık devir-teslim kontrol tablosu ve yedekli yetki (en az 2 sorumlu) matrisi. |
| **Gün 6** | Tüm eski ve yeni üyelerle 30 dakikalık kısa uyum oturumu yap; davranış kurallarını, yönetim dışı iletişim kişilerini, açık arşivi ve kampüs destek kanallarını paylaş. | Topluluk Yönetimi + Güvenilir İletişim Kişileri | Sabit duyuru bağlantısı ve yeni üye oryantasyon paketine eklenmiş kontrol listesi. |
| **Gün 7** | Dönemlik **5 soruluk anonim nabız yoklaması** formunu kurulumdan 4–6 hafta sonra ve her dönem sonunda uygulanacak şekilde hazırla; küçük ekipler için gizlilik eşiğini (`k >= 10`) yapılandır. | Güvenilir İletişim Kişisi (yönetim dışı) + 1 Gönüllü | Kimlik/e-posta/IP toplamayan hazır anket bağlantısı ve yıllık gözden geçirme tarihi. |

---

## 2. Davranış Kurallarını Tüzüğe Uyarlama

Kurallar yalnızca afişte kalmamalı; topluluk tüzüğüne, laboratuvar güvenlik el kitabına veya proje takım sözleşmesine eklenmelidir. Temel metin için doğrudan [Öğrenci Toplulukları ve Proje Takımları için Davranış Kuralları](../cozum-tasarimlari/topluluk-davranis-kurallari.md) şablonunu uyarlayın:

1. **Kapsamı açık yazın:** Yüz yüze toplantı, atölye, laboratuvar, yarışma kampı, saha/sosyal etkinlik ve tüm dijital kanallar (mesajlaşma grupları, e-posta, Git depoları, ortak dokümanlar) kapsam içinde olmalıdır.
2. **Kıdem ve görev sınırını netleştirin:** Yeni üyelere angarya yükleme, bilgi/ekipman saklama veya görevden dışlama açık ihlal olarak tanımlanır.
3. **Kademeli yanıtı tüzüğe bağlayın:** Özel yazılı uyarı → belirli görev/iletişim yetkisinin geçici kısıtlanması → geçici uzaklaştırma → tüzüğe uygun üyelik sonlandırma ve gerekirse kurum danışmanına/[kampüs ombudsmanlığına](../cozum-tasarimlari/ombudsmanlik-modeli.md) yönlendirme.
4. **Otomatik çekilme maddesini ekleyin:** Bildirim yönetim kurulu üyesi, takım kaptanı veya laboratuvar kıdemlisi hakkındaysa ilgili kişi inceleme, oylama ve karar sürecine katılamaz.
5. **Yıllık onay ve güncelleme:** Metin her akademik yıl başında eski/yeni tüm üyelerle yeniden paylaşılır ve yılda bir kez anonim geri bildirimle revize edilir.

---

## 3. Yönetim Kurulu Dışı Güvenilir İletişim Kişisi Seçimi ve İlanı

Mevcut yönetim üyeleriyle ilgili bir sorun çıktığında, yalnızca yönetim kuruluna başvurmak çıkar çatışması yaratır ve bildirimi caydırır.

### Seçim Ölçütleri
- Topluluk içinde dönem başında **en az 2 güvenilir iletişim kişisi** belirlenir; **en az 1'i doğrudan yönetim kurulu, kaptanlık ve finans/oy kararı yetkisi dışında** olmalıdır.
- Yönetim rolü olan biriyle ortak ev arkadaşı, yakın akraba veya aynı kritik değerlendirme/not zincirinde doğrudan bağımlı olan kişiler arasında denge gözetilir.
- Rol her akademik yıl sonunda yenilenir; tek kişi art arda uzun süre aynı yükü taşımaz.

### Görev Sınırları ve Duyuru Şablonu
Güvenilir iletişim kişisi **soruşturmacı veya yargıç değildir**; gizli dinleme, yorumsuz kayıt tutma, seçenek bilgisi verme ve gerekirse kurumsal destek kanalına yönlendirme yapar.

```text
[Topluluk / Takım Adı] — Güvenilir İletişim Kişileri ([Akademik Dönem])

Eğitim, proje, yarışma veya dijital kanal süreçlerinde saygı sınırı ihlali,
dışlama, kıdem baskısı ya da misilleme kaygısı yaşarsanız doğrudan aşağıdaki
kişilere gizlilik içinde ulaşabilirsiniz:

1. Yönetim Kurulu Dışı İletişim Kişisi: [Rol / Birim] — [İletişim Kanalı]
2. İkinci İletişim Kişisi: [Rol / Birim] — [İletişim Kanalı]

İlkeler:
- Bildirimler gizli ve yorumsuz kayıt altına alınır; rızanız olmadan paylaşılmaz.
- Bildirim bir yönetici hakkındaysa ilgili kişi tüm inceleme ve karardan çekilir.
- Kendi kişisel kaydınızı tutmak için [Olay Günlüğü] yönteminden yararlanabilirsiniz.
- Kurum içi bağımsız destek / resmî başvuru haklarınız her zaman saklıdır.
```

> Kişisel kayıt tutma ihtiyacı doğduğunda topluluk üyeleri açık gruplara yazmak yerine yorumsuz gözlem ilkelerini içeren [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md) ve [Hukuka Uygun Delil, Kayıt ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) belgelerine yönlendirilir.

---

## 4. Dijital Kanal Kuralları

Kapalı mesajlaşma grupları en sık akran zorbalığı, mesai dışı baskı ve izinsiz veri paylaşımı üretilen alanlardır. Aşağıdaki 7 kural tüm dijital grupların sabit açıklamasına eklenir:

1. **Kararlar kapalı sohbette değil açık yazılı alanda:** Görev dağılımı, toplantı kararı, bütçe/ekipman tahsisi ve teslim ölçütleri yalnızca kapalı mesajlaşmada bırakılmaz; ortak klasör, Git *issue* veya duyuru panosunda özetlenir.
2. **Hedef gösterme ve küçümseme yasağı:** Kişiyi etiketleyerek alay etme, ekran görüntüsüyle utandırma, lakap takma veya gruptan habersiz dışlama kabul edilmez.
3. **İzinsiz veri ve görüntü paylaşımı yasağı:** Üyelerin telefon numarası, e-postası, fotoğrafı, özel sohbet dökümü veya ses/görüntü kaydı rıza dışında paylaşılamaz ve açık platformlara yüklenemez ([KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)).
4. **Duyuru ve tartışma kanallarını ayırın:** Tek yönlü duyuru kanalı ile serbest sohbet kanalı ayrılır; önemli tarih ve kurallar sohbet akışında kaybolmaz.
5. **İletişim saati ve sınav haftası sınırı:** Acil güvenlik/altyapı arızası dışında gece saatlerinde ve resmî sınav haftalarında anlık yanıt baskısı kurulmaz.
6. **Gereksiz yetki yoğunlaşmasını önleyin:** Her dijital kanalda (Git organizasyonu, ortak sürücü, mesajlaşma grubu, sosyal medya hesabı) en az **2 yetkili** bulunur; kişisel telefon/hesap üzerine tekil sahiplik bırakılmaz.
7. **Moderasyon ve kayıt ilkesi:** Bir kural ihlali oluştuğunda müdahale herkese açık tartışmayla değil, özel yazılı uyarı ve tüzükteki kademeli adımlarla yürütülür; tartışmayı uzatmak yerine konu ilgili iletişim kişisine taşınır.

---

## 5. Açık Arşiv Başlatma

"Eski ekip notları yalnızca seçilmiş kişilere verilir" pratiği devreciliğin ana kaynağıdır. İlk haftada [Açık Kaynak Arşiv Protokolü](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) uyumlu asgari dizin yapısını kurun:

```text
topluluk-acik-arsiv/
├── README.md                  # Katkı kuralları, telif/KVKK uyarısı, bakım sorumluları
├── yonetisim/
│   ├── davranis-kurallari.md  # Güncel tüzük eki ve iletişim kişisi duyurusu
│   ├── dijital-kurallar.md    # Kanal listesi ve yetki matrisi (PII içermez)
│   └── devir-teslim.md        # Yıllık takvim ve kontrol listesi
├── oryantasyon/               # Yeni üyeler için tek sayfalık başlangıç özeti
├── egitim-ve-araclar/         # Lab güvenliği, kurulum ve çalışma rehberleri
└── proje-ders-cikarimlari/    # Kişi hedef göstermeyen teknik hata/ders notları
```

### Açılışta 3 Zorunlu Kontrol
- **Telif ve KVKK filtresi:** Paylaşımı yasak sınav kâğıtları, izinsiz öğretim elemanı slaytları, öğrenci numarası, özel mesaj ekran görüntüsü veya kişisel iletişim bilgisi **yüklenmez**.
- **Eşit erişim:** Kaynaklar "önceki dönemden onay alma" veya "kapalı gruba eklenme" şartına bağlanmaz.
- **Sürüm ve güncellik:** Her rehber dosyasının üstünde `Son Güncelleme: [Ay Yıl]` bilgisi bulunur.

---

## 6. Görev Devir-Teslim Takvimi

Tek kişinin ayrılmasıyla arşivin, hesapların veya bilginin kaybolmasını önlemek için her akademik yıl aşağıdaki takvim uygulanır:

| Dönem / Zaman | Somut Devir-Teslim Eylemi | Zorunlu Kanıt / Çıktı |
| :--- | :--- | :--- |
| **Güz — Hafta 1–2** | Davranış kurallarını, yönetim dışı iletişim kişilerini ve açık arşiv linkini yeni üye oryantasyonunda duyur. | Duyuru metni + güncellenmiş `README.md`. |
| **Güz — Dönem Sonu** | 5 soruluk anonim nabız yoklamasını uygula; toplulaştırılmış sonuçları (`k >= 10` uyumlu) aksiyon notuyla paylaş. | 3 maddelik "Dönem İyileştirme Özeti". |
| **Bahar — Hafta 1–2** | İlk dönemden devreden açık işleri, ekipman/bütçe durumunu ve kanal yetki listesini doğrula. | Güncel yetki matrisi (en az 2 yedekli sahip). |
| **Bahar — Dönem Sonu (Mezuniyet Öncesi En Az 3 Hafta)** | Eski ve yeni sorumlularla **ortak devir oturumu** yap; Git, ortak sürücü, duyuru kanalları, arşiv ve şifre yöneticisi/kurumsal e-posta yetkilerini en az 2 yeni gönüllüye devret. | İmzalı/onaylı `devir-teslim.md` kontrol listesi. |
| **Yaz / Yeni Yıl Hazırlığı** | Eski yöneticilerin gereksiz yönetici yetkilerini kaldır; yeni dönemin davranış kuralları ve iletişim kişisi güncelleme tarihini takvime ekle. | Temizlenmiş erişim listesi. |

---

## 7. Dönemlik 5 Soruluk Anonim Nabız Yoklaması

Uzun anketler katılımı düşürür. Her dönem sonunda (tercihen sınav haftaları dışında) uygulanacak **5 soruluk anonim yoklama**, bireyleri hedef almadan erken uyarı sinyali üretir.

### Form Ayarları ve Gizlilik Kuralları
- **Sıfır tanımlayıcı veri:** Ad-soyad, e-posta, öğrenci numarası, IP adresi, cihaz bilgisi ve kesin gönderim saati toplanmaz; alt grup/birim kırılımı sorulmaz.
- **Küçük ekip / `k >= 10` kuralı:** Yanıt sayısı **10'un altındaysa** (`n < 10`) kesin yüzde, alt kırılım veya grafik yayımlanmaz; yalnızca yönetim dışı iletişim kişisi tarafından tekil risk taraması yapılır ve gerektiğinde genel iyileştirme hatırlatması paylaşılır. `n >= 10` olduğunda ortalama yerine/yanında **medyan** ve düşük skor (1–2) oranı özetlenir.

### 5 Soru (1: Kesinlikle Katılmıyorum — 5: Kesinlikle Katılıyorum)

1. **Kaynak ve görev eşitliği:** "Topluluk/takım içindeki bilgi, doküman, ekipman ve görevlere yeni ya da eski üye ayrımı olmaksızın eşit erişebiliyorum."
2. **Güvenli eleştiri ve saygı:** "Toplantılarda ve dijital kanallarda fikrime veya hatama yönelik eleştiriler kişisel aşağılama yerine yapıcı biçimde yapılıyor."
3. **Dijital sınırlar:** "Dijital gruplarda hedef gösterilme, izinsiz veri paylaşımı veya sınav/gece saatlerinde haksız yanıt baskısı yaşamıyorum."
4. **Başvuru kanalına güven:** "Bir sorun yaşarsam yönetim kurulu dışı güvenilir iletişim kişisine ya da kurum destek birimine misilleme korkusu olmadan ulaşabilirim."
5. **Açık uçlu erken uyarı (isteğe bağlı):** "Önümüzdeki dönem iyileştirilmesi gereken en önemli yapısal veya iletişim sorunu nedir? *(Lütfen isim, tarih veya kimlik ortaya çıkaran bilgi yazmayın.)*"

> **Sonuçları Değerlendirme Notu:** 1–4. sorularda belirgin düşüş veya 5. soruda tekrarlayan yapısal tema görülürse, bireysel suçlama aranmaksızın görev dağılımı, dijital kanal kuralları veya açık arşiv güncellenir; ağır ihlal/misilleme şüphesi varsa doğrudan [kampüs ombudsmanlığı / destek birimi](../cozum-tasarimlari/ombudsmanlik-modeli.md) kanalı hakkında tüm üyelere toplu bilgilendirme yapılır.

---

## İlgili Proje Belgeleri

- [Öğrenci Toplulukları ve Proje Takımları için Davranış Kuralları](../cozum-tasarimlari/topluluk-davranis-kurallari.md)
- [Açık Kaynak Bölüm ve Topluluk Arşiv Protokolü](../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md)
- [Bağımsız Kampüs Ombudsmanlığı Tasarım Modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md)
- [Olay Günlüğü Şablonu](../araclar-ve-sablonlar/olay-gunlugu-sablonu.md)
- [Hukuka Uygun Delil, Kayıt ve KVKK Rehberi](../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md)
