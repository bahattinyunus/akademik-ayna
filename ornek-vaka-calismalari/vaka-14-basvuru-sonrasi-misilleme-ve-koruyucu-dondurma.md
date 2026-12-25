# Vaka 14: Başvuru Sonrası Misilleme ve Koruyucu Dondurma (Standstill)

![Misilleme karşıtı koruma kalkanı illüstrasyonu](../gorseller/misilleme-karsiti-koruma-kalkani.jpg)

> **Kurgusal ve Anonimlik Uyarısı:** Bu vaka tamamen kurgusal ve anonimdir; hiçbir gerçek kişiyi, kurumu veya yargı dosyasını temsil etmez. Genel süreç farkındalığı amaçlıdır; hukuki danışmanlık yerine geçmez.

> **"Şikâyetçiler, mağdurlar, tanıklar ve bilgi verenler (whistle-blowers) mağduriyet ve misillemeye karşı açıkça korunmalıdır."**
> — *ILO Violence and Harassment Recommendation No. 206 (R206), Paragraf 7(g)*

> **"Psikolojik tacizle mücadele öncelikle işveren ve yöneticilerin sorumluluğundadır; gizlilik içinde ivedilikle inceleme yürütülmesi esastır."**
> — *2025/3 sayılı Cumhurbaşkanlığı Genelgesi (RG 32833)*

## 1. Hukuki Bilgilendirme Uyarısı

Örnek süreç `2025/3 Cumhurbaşkanlığı Genelgesi`, `657 sayılı Kanun m. 21`, `2547 sayılı Kanun m. 13/b-4`, `6701 sayılı Kanun` ve `6098 TBK m. 417` çerçevesinde kurgulanmıştır. Somut olaylarda bir avukattan ve güncel resmî mevzuattan ([mevzuat.gov.tr](https://www.mevzuat.gov.tr)) destek alın.

## 2. Kurgusal Özet ve Zaman Çizelgesi

Bir devlet üniversitesinde görev yapan araştırma görevlisi, sistematik angarya ve yazılı ölçüt dışı görev dağılımına karşı EBYS kayıtlı bir kurum içi inceleme başvurusu yapar. Başvurudan yalnızca 12 gün sonra, hiçbir yazılı hizmet gereği gösterilmeksizin uzak bir birime geçici görevlendirme (`2547 m. 13/b-4`) yazısı tebliğ edilir.

- **Gün 0:** `Dilekçe 3` ile EBYS kayıtlı kurum içi inceleme başvurusu (`EBYS-ORNEK-001`).
- **Gün 12:** Önceki görev planından habersiz farklı bir kampüs birimine süresiz geçici görevlendirme yazısı tebliğ edilir.
- **Gün 14:** Başvuru sahibi **Dilekçe 14** ile misilleme bildirimi ve **koruyucu dondurma (*standstill*)** talep eder; eş zamanlı olarak `13/b-4` görevlendirmesi için **Dilekçe 9** hazırlar.

## 3. Örüntü Kodları ve Kök Nedenler

- **Örüntü Kodları:** `AA-07` (cezalandırıcı geçici görevlendirme), `ID-04` (süreç ve koruma kör noktası).
- **Kök Nedenler:** Çıkar çatışmalı denetim (ilk başvurunun incelenen hiyerarşiye geri düşmesi), misilleme karşıtı otomatik dondurma mekanizmasının yokluğu ve `R1` suskunluk sarmalı.

## 4. Adım Adım Ne Yapılmalı?

1. **Önce–sonra zaman çizelgesi kur:** Başvuru tarihi/EBYS numarası ile görevlendirme tebliği arasındaki 12 günlük bağı belgeleyen kronolojik tablo oluştur.
2. **Koruyucu dondurma talebi (`Dilekçe 14`):** Çıkar çatışması olan kişilerin incelemeden çekilmesini ve kararın inceleme sonuna kadar dondurulmasını yazılı iste.
3. **`13/b-4` hizmet gereği itirazı (`Dilekçe 9`):** Geçici görevlendirmenin süresini ve somut kamu yararını sorgula.
4. **Dış kanal süresi ve dosya denetimi:** `dosya_hazirlik_denetleyici.py` ile kanıt zincirini kontrol et; `İYUK` 60 gün ve `KDK` 6 ay sürelerini [Süre Hesaplayıcı](../docs/sure-hesaplayici.html) ile `.ics` takvimine ekle.

## 5. Kritik Süreler Tablosu

| Aşama | Süre / Dayanak | Not |
| :--- | :--- | :--- |
| Koruyucu dondurma bildirimi | **Gecikmeksizin (ilk 3–5 iş günü hedef)** | `2025/3` Genelgesi ve protokol hedefi |
| Kurumsal misilleme izleme | **30., 60. ve 180. gün** | Misilleme Karşıtı Protokol standardı |
| İdareye itiraz / zımni ret | **30 gün** (`İYUK m. 10/11`) | Sessiz kalınırsa ret sayılır |
| İptal davası açma süresi | **60 gün** (`İYUK`) | Tebliğ tarihinden başlar |

## 6. Sık Yapılan Hatalar

- İlk başvuru ile olumsuz işlem arasındaki tarih bağını ve EBYS numarasını göstermeden soyut *"mobbing yapıyorlar"* iddiası yazmak.
- Yeni görevlendirme tebliğ edildiğinde 60 günlük `İYUK` dava süresini kurum içi yanıt beklerken kaçırmak.
- Süreç içinde tanıkların adını rızaları olmadan yazışmalarda açık etmek.

## 7. Çözüm Tasarımı Bağlantıları

- [Misilleme Karşıtı İzleme ve Koruma Protokolü](../cozum-tasarimlari/misilleme-karsiti-izleme-ve-koruma-protokolu.md)
- [Kart 14: Misilleme Karşıtı Acil Koruma Kartı](../hizli-basvuru-kartlari/kart-14-misilleme-karsiti-acil-koruma-karti.md)
- [Protokol Stüdyosu — Yönerge Uyarlayıcı](../docs/protokol-studyosu.html)

## 8. Eğitim / Atölye İçin 4 Tartışma Sorusu

1. Misilleme şüphesinde "koruyucu dondurma (*standstill*)" neden soruşturmanın adilliğini de korur?
2. Bir yönetici, geçici görevlendirmeyi şikâyet sonrası yapmak zorunda kaldığında nesnel hizmet gereğini nasıl kanıtlamalıdır?
3. 30/60/180 günlük takip mekanizmasında hangi veriler `k >= 10` kuralıyla yıllık raporlanmalıdır?
4. Tanıkların misilleme korkusunu azaltmak için birim düzeyinde hangi yapısal önlemler alınabilir?
