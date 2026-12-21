# Ölçüm Metodolojisi, k-Anonimlik Gizlilik Standardı ve Yıllık Şeffaflık Raporu Açık Veri Şeması

![Açık veri ve k-anonimlik illüstrasyonu](../gorseller/acik-veri-ve-k-anonimlik.jpg)

> **Amaç:** Bu teknik rapor ve denetim notu, `akademik-ayna` deposundaki anonim kampüs iklim anketi ile yıllık ombudsmanlık şeffaflık raporunun bilimsel geçerlik-güvenirliğini, istatistiksel ifşa kontrolü (SDC) standartlarını ve makinece okunabilir açık veri şemasını tanımlamak üzere hazırlanmıştır. Ayrıca mevcut ölçüm, tasarım ve doğrulama dosyalarına ilişkin somut tutarlılık ve kalite gözlemleri içerir.
>
> **Kapsam Notu:** Bu belge yalnızca araştırma ve standart önerisi niteliğindedir; gerçek kişi, kurum veya birim verisi (PII) içermez. Bölüm 3'teki tüm sayısal örnekler kurgusal ve anonimdir.

---

## İçindekiler

1. [`kampus-iklim-anketi.md` İçin Psikometrik Doğrulama ve Uygulama Rehberi](#1-kampus-iklim-anketimd-için-psikometrik-doğrulama-ve-uygulama-rehberi)
2. [Küçük Hücre Bastırma ve k-Anonimlik (`k >= 10`) Uygulama Protokolü](#2-küçük-hücre-bastırma-ve-k-anonimlik-k-10-uygulama-protokolü)
3. [Yıllık Anonim Şeffaflık Raporu İçin Standart JSON ve CSV Açık Veri Şeması](#3-yıllık-anonim-şeffaflık-raporu-için-standart-json-ve-csv-açık-veri-şeması)
4. [Mevcut Depo Tutarlılık ve Kalite Denetim Notu](#4-mevcut-depo-tutarlılık-ve-kalite-denetim-notu)
5. [Kaynakça ve Doğrulama Çerçevesi](#5-kaynakça-ve-doğrulama-çerçevesi)

---

## 1. `kampus-iklim-anketi.md` İçin Psikometrik Doğrulama ve Uygulama Rehberi

Mevcut [kampüs iklim anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md), 5 boyutlu (A–E) ve 25 kapalı uçlu 5'li Likert maddesi ile 3 isteğe bağlı açık uçlu yapısal sorudan oluşan bir **erken uyarı aracıdır**. Bu havuzun kurumsal karar alma, boylamsal izleme ve üniversiteler arası karşılaştırmalarda savunulabilir biçimde kullanılabilmesi için aşamalı psikometrik doğrulamadan geçirilmesi gerekir.

### 1.1. Kapsam Geçerliği (Content Validity)

Madde havuzunun yükseköğretimde psikolojik taciz ve yapısal risk göstergelerini eksiksiz ve çarpıtmadan temsil ettiğini doğrulamak için saha uygulamasından önce uzman değerlendirmesi yürütülmelidir:

- **Uzman paneli:** En az 7–10 kişilik disiplinler arası panel (ölçme ve değerlendirme, örgütsel psikoloji, yükseköğretim hukuku, öğrenci temsilcisi, araştırma görevlisi/akademisyen temsilcisi ve ombudsmanlık/etik kurul deneyimi olan uzman).
- **Nicel ölçütler:**
  - **CVR (Lawshe Kapsam Geçerlik Oranı):** Her madde "gerekli / yararlı ama gereksiz / gereksiz" olarak puanlanır. Örneğin 10 uzman için $\text{CVR} \ge 0.62$ hedeflenir.
  - **I-CVI ve S-CVI/Ave:** "İlgili" veya "oldukça ilgili" (3–4/4 puan) oranları üzerinden madde düzeyinde $\text{I-CVI} \ge 0.78$, ölçek genelinde $\text{S-CVI/Ave} \ge 0.90$ aranır.
- **Bilişsel görüşme (Cognitive Interviewing):** Farklı statülerden (lisans, lisansüstü, araştırma görevlisi, öğretim üyesi, idari/kısmi zamanlı personel) 8–12 katılımcıyla sesli düşünme (*think-aloud*) görüşmesi yapılarak muğlak ifadeler (ör. Madde 15'teki "belirsizlik baskı aracı", Madde 9'daki "devrecilik", Madde 14'teki "adil katkı/yazarlık") test edilir.
- **Madde yönü dengesi (Onaylama Yanlılığı Riski):** Mevcut anketteki 25 kapalı uçlu maddenin tamamı pozitif yönde kurulmuştur. Puanlamayı sade tutması avantaj olsa da *katılma/onaylama yanlılığı* (*acquiescence bias*) ve *düz çizgi yanıtlamaya* (*straight-lining*) açıktır. Geçerleme çalışmasında iki seçenek test edilmelidir: (a) her boyutta 1 adet ters kodlanan kontrol maddesi eklemek veya (b) pozitif yapıyı koruyup anket başına/sonuna 1 adet düşük dikkat filtresi (ör. sürtünmesiz tutarlılık kontrolü) ile yanıt süresi dağılımı denetimi koymak.

### 1.2. İç Tutarlılık Güvenirliği (Cronbach's $\alpha$ ve McDonald's $\omega$)

Klasik ölçme uygulamalarında yalnızca Cronbach's $\alpha$ raporlamak yaygın olsa da $\alpha$, tüm maddelerin gizil değişkene eşit yüklendiğini varsayan **tau-eşdeğerlik** (*tau-equivalence*) koşuluna duyarlıdır. Bu nedenle modern psikometri standartları uyarınca her alt boyut için **Cronbach's $\alpha$ ve McDonald's $\omega$ birlikte** raporlanmalıdır.

| Metrik | Eşik Aralığı | Yorum | Uygulama Kararı |
| :--- | :---: | :--- | :--- |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $< 0.60$ | Yetersiz | Alt boyut yapısını gözden geçir; madde çıkar veya yeniden yaz. |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $0.60\text{–}0.69$ | Sınırda (yalnızca keşif amaçlı) | Erken pilot için izlenebilir; kurumsal raporlama öncesi iyileştirme gerekir. |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $0.70\text{–}0.79$ | Kabul edilebilir | Standart kurumsal izleme raporlaması için uygundur. |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $0.80\text{–}0.89$ | İyi | Alt boyutlar arası karşılaştırma ve boylamsal izleme için güçlü düzey. |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $0.90\text{–}0.95$ | Mükemmel | Yüksek iç tutarlılık; madde dağılımını izle. |
| Cronbach's $\alpha$ / McDonald's $\omega$ | $> 0.95$ | Madde tekrarı (redundancy) uyarısı | Birbirinin aynısı/çok benzer maddeleri sadeleştirerek anket yorgunluğunu azalt. |

- **Düzeltilmiş madde-toplam korelasyonu (*Corrected Item-Total Correlation*):** Her madde için $r_{it} \ge 0.30$ beklenir. Altındaki maddeler (ve çıkarıldığında $\alpha$'yı belirgin artıran maddeler) içerik değeri gözetilerek revize edilir.
- **Sıralı (ordinal) veri notu:** 5'li Likert verisi çarpık dağıldığında (özellikle yüksek riskli birimlerde tavan/taban etkisi oluştuğunda) standart Pearson korelasyonu yerine **polikorik korelasyon matrisi** üzerinden hesaplanan ordinal $\alpha$ / $\omega$ değerleri de ek analiz olarak sunulmalıdır.

### 1.3. Test-Tekrar Test Güvenirliği (Zamansal Kararlılık)

İklim algısı kısa aralıkta (ör. 2–3 hafta) dramatik biçimde değişmemelidir; bu nedenle aynı anonim eşleştirme anahtarıyla (kişisel veri tutmadan, katılımcının kendi ürettiği rastgele parola/token ile — ör. tek yönlü hashlenmiş, ham metni saklanmayan) test-tekrar test uygulanır:

- **Aralık:** 14–21 gün (hafıza etkisini azaltacak kadar uzun, dönem içi kriz/sınav şoklarını dışlayacak kadar kısa; vize/final haftalarından kaçınılmalıdır).
- **Örneklem:** En az $n = 60\text{–}100$ eşleştirilebilir katılımcı.
- **Hedef istatistik:**
  - **Sınıf İçi Korelasyon Katsayısı (ICC, iki yönlü karma, mutlak uyum):** $\text{ICC} \ge 0.70$ kabul edilebilir; $\text{ICC} \ge 0.80$ güçlü zamansal kararlılık.
  - **Spearman $\rho$ veya Pearson $r$:** $r \ge 0.70$ (karşılaştırma amaçlı; NAQ-R Türkçe uyarlamasında Aydın ve Öcel, 2009 çalışmasında test-tekrar test güvenirliği $.80$ olarak raporlanmıştır).
  - **Ölçümün Standart Hatası (SEM) ve En Küçük Anlamlı Değişim (MDC):** 6 aylık yeniden ölçümlerde 0.15 puanlık bir düşüşün gürültü mü gerçek bozulma mı olduğunu ayırt etmek için boyut bazlı SEM hesaplanmalıdır.

### 1.4. Yapı Geçerliği: Açımlayıcı (AFA) ve Doğrulayıcı Faktör Analizi (DFA)

Anketin kuramsal 5 boyutlu yapısının (A–E) ampirik veride doğrulanması iki bağımsız alt örneklemde (ör. toplam örneklemin rastgele %50/%50 bölünmesi veya farklı dönem/kampüs örneklemleri) yürütülmelidir:

1. **Veri uygunluğu (AFA öncesi):**
   - Kaiser-Meyer-Olkin ($\text{KMO}) \ge 0.80$ (asgari kabul $.70$).
   - Bartlett Küresellik Testi: $p < 0.001$.
   - Faktörleme yöntemi: Likert verisi için **WLSMV** veya **PAF / ULS** + eğik döndürme (*Oblimin / Promax*; boyutların ilişkili olması beklendiğinden).
   - Faktör sayısı kararı: Yalnızca özdeğer $> 1$ (Kaiser ölçütü) değil; **Paralel Analiz** ve *scree plot* birlikte kullanılır.
   - Yük eşikleri: Faktör yükü $\ge 0.40$, çapraz yük (*cross-loading*) farkı $\ge 0.20$.

2. **Doğrulayıcı Faktör Analizi (DFA) uyum ölçütleri:**
   Hu ve Bentler (1999) kombinasyon ölçütleri temel alınır (tekil eşik yerine **birleşik değerlendirme** esastır; örneklem büyüklüğü ve model karmaşıklığıyla birlikte yorumlanır):

| Uyum İndeksi | İyi Uyum (Hedef) | Kabul Edilebilir Aralık | Not |
| :--- | :---: | :---: | :--- |
| $\text{CFI}$ | $\ge 0.95$ | $0.90\text{–}0.94$ | Karşılaştırmalı uyum indeksi |
| $\text{TLI}$ (NNFI) | $\ge 0.95$ | $0.90\text{–}0.94$ | Model karmaşıklığını cezalandırır |
| $\text{RMSEA}$ | $\le 0.06$ | $0.06\text{–}0.08$ | %90 güven aralığı ile raporlanmalıdır |
| $\text{SRMR}$ | $\le 0.08$ | $0.08\text{–}0.10$ | Faktör kovaryans sapmalarına duyarlıdır |

3. **Ölçüm değişmezliği (*Measurement Invariance*):**
   Birim/statü (ör. lisans vs. lisansüstü, öğrenci vs. akademik personel) karşılaştırması yapılacaksa yapısal (configural), metrik (weak) ve skaler (strong) değişmezlik ($\Delta\text{CFI} \le 0.010$ ve $\Delta\text{RMSEA} \le 0.015$) test edilmelidir. Değişmezlik sağlanmazsa farklı statü gruplarının ham ortalamaları doğrudan sıralanmamalıdır.

### 1.5. Uluslararası ve Ulusal Ölçeklerle Eşleştirme (NAQ-R ve LIPT-45)

`kampus-iklim-anketi.md`, doğrudan tekil "kurban/fail" teşhisi koyan bir klinik ölçek değil, **birim düzeyinde koruyucu faktör ve yapısal risk sinyali** ölçen ters yönlü bir iklim aracıdır. Yine de yakınsak geçerlik (*convergent validity*) için temel literatür ölçekleriyle kavramsal eşleştirme yapılmalıdır:

- **NAQ-R (*Negative Acts Questionnaire–Revised*, Einarsen, Hoel & Notelaers, 2009):** 22 madde; orijinal Birleşik Krallık çalışmasında ($N = 5\,288$) 3 faktör (*işle ilgili yıldırma*, *kişiye yönelik yıldırma*, *fiziksel gözdağı*) ve Cronbach's $\alpha = .90$. Türkçe uyarlamalarda Aydın ve Öcel (2009; $N = 100$) tek faktörlü yapı ve $\alpha = .88$ (test-tekrar test $.80$), Karaahmet vd. (2013; NAQ-TR, $N = 456$) 4 faktörlü yapı (*kişisel tehdit ve izolasyon*, *işle ilgili tehdit*, *istikrarsızlaştırma*, *aşırı iş yükü*) ve $\alpha = .912$ raporlamıştır.
- **LIPT-45 (*Leymann Inventory of Psychological Terror*, Heinz Leymann, 1990'lar):** 45 madde ve 5 boyut (*iletişim/kendini ifade*, *sosyal ilişkiler/izolasyon*, *kişisel itibar*, *mesleki durum ve yaşam kalitesi*, *fiziksel sağlık/tehdit*). Klasik Leymann operasyonel ölçütü en az haftada bir kez ve en az 6 ay süreklilik arar. Uluslararası uyarlamalarda $\alpha$ genellikle $0.80\text{–}0.92$ aralığındadır; Türkiye'de akademik/sağlık bilimleri ortamlarına yönelik uyarlamalarda $\alpha > 0.80$ ve $\text{CFI/TLI} > 0.90$ uyum düzeyleri bildirilmiştir.
- **Yükseköğretime özgü Türkçe ölçek referansları:** Yakınsak geçerlik doğrulamalarında Yaman ve Cemaloğlu'nun eğitim/kurum bağlamlı Mobbing Ölçeği (23 madde, 4 faktör; $\alpha = .77\text{–}.91$) ile Önder ve Cemaloğlu (2025) tarafından yükseköğretim kurumlarına özgü geliştirilen Akademik Mobbing Ölçeği (32 madde, 6 faktör; genel $\alpha = .95$) tamamlayıcı karşılaştırma ölçütleri olarak değerlendirilebilir.

| İklim Anketi Boyutu | Madde Aralığı | İlgili `akademik-ayna` Eksenleri | NAQ-R Karşılık Boyutu | LIPT-45 Karşılık Boyutu | Yakınsak Geçerlik Beklentisi* |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **A. Değerlendirme ve Karar Şeffaflığı** | 1–5 | `OA`, `AA`, `ID` | İşle ilgili yıldırma (bilgi/kaynak/karar engelleme) | Mesleki durum ve yaşam kalitesi; iletişim engelleme | Negatif korelasyon (orta–güçlü) |
| **B. İletişim Kültürü ve Saygı** | 6–10 | `OA`, `AA`, `AD` | Kişiye yönelik yıldırma ve fiziksel/sözel gözdağı | Kendini ifade ve iletişim; kişisel itibar | Negatif korelasyon (güçlü) |
| **C. Görev, Yük ve Emek Adaleti** | 11–15 | `OA`, `AA`, `ID` | İşle ilgili yıldırma (aşırı/anlamsız iş, emeği yok sayma) | Mesleki durum ve yaşam kalitesi | Negatif korelasyon (güçlü) |
| **D. Denetim, Güvenlik ve Başvuru Kanalları** | 16–20 | `OA`, `AA`, `ID` | Dolaylı koruyucu boyut (düşük güvende suskunluk sarmalı) | Tehdit/misilleme ve sağlık/güvenlik riski (ters yön) | Negatif korelasyon (orta) |
| **E. Akran İklimi ve Dijital Ortam** | 21–25 | `AD`, `OA` | Kişiye yönelik dışlama/izolasyon (çevrim içi uzantı) | Sosyal ilişkiler (izolasyon) ve kişisel itibar | Negatif korelasyon (orta–güçlü) |

*\*İklim anketinde yüksek puan sağlıklı ortamı, NAQ-R/LIPT-45'te yüksek puan olumsuz davranış sıklığını gösterdiği için beklenen korelasyon **negatiftir** (ör. $r = -0.45$ ile $-0.70$ arası). Bu test yalnızca pilot doğrulama örneklemi içinde gönüllü ve tek oturumlu olarak yapılmalıdır.*

> **Kritik ayrım:** NAQ-R ve LIPT-45 bireysel maruziyet sıklığını ölçer; `kampus-iklim-anketi.md` ise bireysel vaka tespit aracı değil, **birim düzeyinde yapısal erken uyarı aracıdır**. Bu nedenle NAQ-R veya LIPT'ten yüksek puan alan birimlerde doğrudan idari suçlama değil, bağımsız ombudsman eşliğinde nitel inceleme ve süreç denetimi başlatılmalıdır.

### 1.6. Pilot Uygulama ve Risk Skoru İyileştirme Protokolü

| Aşama | Hedef Örneklem | Süre / Zamanlama | Temel Çıktılar ve Çıkış Kriteri |
| :--- | :--- | :--- | :--- |
| **1. Uzman ve Bilişsel Pilot** | 7–10 uzman + 8–12 katılımcı | 2 hafta | $\text{I-CVI} \ge 0.78$, $\text{S-CVI/Ave} \ge 0.90$, anlaşılırlık revizyonu |
| **2. Küçük Ölçekli Saha Pilotu** | En az $N = 150\text{–}200$ (farklı rol/birim) | 2 hafta | Ön $\alpha$/$\omega$, madde-toplam $r_{it}$, açık uçlu soru risk taraması, tamamlanma süresi (hedef $< 7$ dk) |
| **3. Ana Doğrulama (AFA + DFA)** | $N \ge 400\text{–}600$ (ör. madde başına $\ge 10\text{–}20$ kişi; AFA ve DFA ayrı alt örneklemlerde) | 3–4 hafta (sınav dönemi dışı) | $\text{CFI/TLI} \ge 0.95$, $\text{RMSEA} \le 0.06$, $\text{SRMR} \le 0.08$, ölçüm değişmezliği |
| **4. Test-Tekrar Test & Yakınsak Geçerlik** | $n \ge 60\text{–}100$ eşleşmiş yanıt (anonim token ile) | 14–21 gün arayla | $\text{ICC} \ge 0.70$, NAQ-R/LIPT ile beklenen negatif korelasyon |

**Mevcut Risk Skoru Eşiklerine Eklenmesi Önerilen Tamamlayıcı Göstergeler:**
`kampus-iklim-anketi.md` şu an yalnızca boyut ortalamasına ($S \in [1, 5]$) bakmaktadır. Ortalama skor, birim içi kutuplaşmayı (bimodal dağılım) maskeleyebilir (ör. katılımcıların %70'i 4–5 verirken %30'u 1–2 verirse ortalama $\approx 3.55$ görünür). Bu nedenle her boyut için şunlar birlikte raporlanmalıdır:
- **Ortalama** yanında **medyan**, **standart sapma (SD)** ve **çeyrekler arası aralık (IQR)**.
- **Düşük skor oranı (*Bottom-2-Box*):** 1 veya 2 puan verenlerin yüzdesi (ör. $\ge \%25$ ise ortalama 3.00 üstünde olsa dahi "gizli alt grup riski" uyarısı verilir).
- **Boyut D kritik eşik kuralı:** Güvenlik/misilleme boyutunda (özellikle `D-17`, `D-18`) genel ortalama ne olursa olsun *Bottom-2-Box* $\ge \%30$ ise bağımsız ön inceleme tetiklenir.
- **Katılım oranı ve yanıtlama yanlılığı notu:** Hedef kitle büyüklüğüne göre yanıt oranı (ör. %15 altı düşük temsil uyarısı) şeffaf biçimde belirtilir.

---

## 2. Küçük Hücre Bastırma ve k-Anonimlik (`k >= 10`) Uygulama Protokolü

`kampus-iklim-anketi.md` ve `ombudsmanlik-modeli.md` hâlihazırda `n >= 10` eşiğini benimsemiştir. Ancak yalnızca $n < 10$ olan hücreleri gizlemek (**birincil bastırma**), toplamlar veya çapraz kırılımlar üzerinden çıkarma işlemiyle gizli değerlerin yeniden hesaplanmasına (**artık ifşa / *residual disclosure***) açık bırakır.

### 2.1. Temel Kavramlar ve Tehdit Modeli

- **Yarı-tanımlayıcılar (*Quasi-identifiers*):** Tek başına kişiyi belirlemese de birleştirildiğinde tekilleştiren değişkenler (ör. `birim + rol + sınıf/kıdem + yıl`).
- **k-Anonimlik ($k \ge 10$):** Yayımlanan her tablo hücresinin veya çapraz sorgu çıktısının arkasında en az **10 farklı katılımcı/dosya** bulunması ilkesidir.
- **Doğrudan ve dolaylı ifşa riski:** Küçük bölümlerde, özel laboratuvarlarda, tekil yüksek lisans/doktora gruplarında veya azınlık alt gruplarında *yerel bilgiye sahip bir okuyucu* (ör. bölüm başkanı veya akran grubu), dış bilgisiyle birleşik çıkarma yaparak bir kişinin yanıtını veya başvuru yaptığını tahmin edebilir.
- **Homojenlik (sıfır çeşitlilik) riski:** $n = 12$ olsa bile tüm katılımcılar aynı şıkkı işaretlerse (ör. %100 "Kesinlikle Katılmıyorum") bireysel görüş ifşa olur. Bu nedenle oran/dağılım tablolarında **$k$-anonimliğe ek olarak homojenlik kuralı** uygulanır: herhangi bir yanıt kategorisinin yüzdesi $\%100$ (veya tek hücre hariç diğerleri toplamda $< 5$ kişi) olduğunda kesin yüzde yerine `> %90` veya `< %10` aralığı yayımlanır.

### 2.2. Birincil ve İkincil (Tamamlayıcı) Bastırma Kuralları

1. **Adım 1 — Üst Birim Birleştirme (*Coarsening / Roll-up*):**
   Hücre bastırmadan önce mümkünse küçük birimler önceden tanımlı mantıksal bir üst kümeye birleştirilir (ör. 10'un altındaki bölüm/enstitü anabilim dalları → `DIGER-BIRLESTIRILMIS` veya fakülte düzeyi). Birleştirilen küme de $n < 10$ ise daha üst düzeye (`KAMPUS-GENELI`) alınır.

2. **Adım 2 — Birincil Bastırma (*Primary Suppression*):**
   - Sayım tablolarında (ombudsmanlık başvuruları, tekrarlayan kök neden sayıları): `0 < n < 10` olan tüm hücreler bastırılır.
   - `n = 0` hücreleri: Sıfırın kendisi nadiren hassastır; ancak **gizlilik ihlali, misilleme şikâyeti veya küçük birim × ağır ihlal** gibi durumlarda `0` değerinin bilinmesi, aynı satırdaki diğer tekil gizli hücreyi açığa çıkarabilir. Bu nedenle sıfır hücreleri satır/sütun toplam sızıntısı denetimine dahil edilir.
   - Ortalama/yüzde tablolarında (iklim anketi): `n < 10` olan her alt boyut istatistiği ve `10 - n` farkıyla tekil kişiyi ortaya çıkarabilecek tamamlayıcı oranlar bastırılır.

3. **Adım 3 — İkincil / Tamamlayıcı Bastırma (*Secondary / Complementary Suppression*):**
   Birincil olarak bastırılmış bir hücrenin bulunduğu **her satır ve her sütunda**, değerin toplamdan çıkarılarak hesaplanmasını engellemek için **en az bir ek hücre daha** bastırılır (mümkünse bilgi kaybını minimize etmek üzere en küçük uygun ikinci hücre veya 2×2 kare desen seçilir).

   **Pedagojik Örnek — Neden Yalnızca Birincil Bastırma Yetmez?**

   *(Kurgusal sayım tablosu — satır toplamlarından sızıntı)*

   | Birim | `OA` | `AA` | `AD` | `ID` | Toplam |
   | :--- | :---: | :---: | :---: | :---: | :---: |
   | `FAK-SAG` *(yalnız birincil bastırma — **HATALI**)* | 14 | `*` | 11 | 10 | 41 |

   > Yukarıdaki satırda `AA` bastırılmış olsa da okuyucu `41 - (14 + 11 + 10) = 6` hesabıyla `AA`'nın tam olarak **6** olduğunu kolayca bulur!

   **Doğru Uygulama (2×2 ikincil bastırma ile):**

   | Birim | `OA` | `AA` | `AD` | `ID` | Toplam |
   | :--- | :---: | :---: | :---: | :---: | :---: |
   | `FAK-MUH` | 18 | 11 | 14 | 12 | 55 |
   | `FAK-SOS` | 16 | 10 | 13 | 10 | 49 |
   | `FAK-SAG` | 14 | `*` | `*` | 10 | 41 |
   | `DIGER-ENS` | 12 | `*` | `*` | 11 | 38 |
   | **Toplam** | **60** | **36** | **44** | **43** | **183** |

   *(Bu 2×2 blokta satır gizli toplamları 17 ve 15, sütun gizli toplamları 15 ve 17'dir. Tekil değerler toplamlardan tek anlamlı biçimde çözülemez; birden fazla tam sayı dağılımı aynı marjinal toplamları sağlar.)*

4. **Adım 4 — Tek Tip Bastırma Etiketi (Sızıntı Önleme):**
   Kamuya açık JSON ve CSV dosyalarında `birincil_bastirma` ile `ikincil_bastirma` **ayrı kodlarla etiketlenmez**. Tüm bastırılmış hücreler tek tip bir kodla işaretlenir (JSON'da `null` + `"durum": "SUPPRESSED_K10"`, CSV'de boş/`*` ve `durum = SUPPRESSED_K10`). Ayrı etiketleme, saldırgana hangi hücrenin kesin olarak `< 10` olduğunu bildirir.

5. **Adım 5 — Yıllar Arası ve Çoklu Rapor Fark Saldırısı (*Differencing Attack*) Kontrolü:**
   - 6 aylık ara ölçüm ile yıllık rapor arasında veya iki farklı filtrelenmiş pano arasında küçük farklar (ör. yeni katılan 2–3 kişi) ifşa üretebilir.
   - Bu nedenle **etkileşimli filtreli açık pano** yerine yalnızca önceden denetlenmiş, statik yıllık rapor tabloları yayımlanmalıdır.
   - Birim sınırları/birleştirme kümeleri yıldan yıla zorunlu olmadıkça değiştirilmez; değiştirilirse önceki yılla çapraz fark kontrolü yapılır.

### 2.3. Açık Uçlu Yanıtlar (Soru 26–28) ve Ombudsmanlık Metinleri İçin Anonimleştirme

Sayısal k-anonimlik, serbest metinlerdeki dolaylı kimlik ifşasını tek başına önlemez. Aşağıdaki adımlar zorunludur:

1. **Ham metin paylaşımı yasağı:** Açık uçlu yanıtların ham hâli birim yöneticileriyle veya kamuoyuyla paylaşılmaz; yalnızca hiyerarşiden bağımsız analiz ekibi erişir.
2. **Otomatik + manuel PII temizleme:** E-posta, telefon, TCKN, kişi adı, laboratuvar/oda numarası, benzersiz tarih-olay birleşimleri ve özgün ifade kalıpları temizlenir.
3. **Tematik kodlama ve eşik:** Açık uçlu yanıtlar tema bazında kodlanır; yalnızca en az **$k \ge 10$** farklı yanıtta tekrarlanan temalar birim düzeyinde raporlanır (daha az tekrarlayan temalar üst birim/kampüs genelinde birleştirilir veya yalnızca yapısal risk özeti olarak anonimleştirilir).
4. **Sıralama ve zaman damgası gizleme:** Yanıtlar kronolojik sıra veya kesin saat bilgisi olmadan karıştırılarak (*shuffled*) ve yalnızca dönem/ay düzeyinde saklanır.

### 2.4. Bastırma Karar Akış Şeması

```mermaid
flowchart TD
    A["Ham toplulaştırılmış tablo / birim kırılımı"] --> B{"Hücre n >= 10 mu?"}
    B -- "Hayır (0 < n < 10)" --> C["Üst birimle birleştirme mümkün mü?"]
    C -- "Evet" --> D["Üst kümeye al (ör. DIGER-BIRLESTIRILMIS) ve yeniden test et"]
    D --> B
    C -- "Hayır" --> E["Birincil bastırma işaretle"]
    B -- "Evet" --> F{"Homojenlik riski var mı? (ör. %100 tek kategori)"}
    F -- "Evet" --> G["Aralık göster (>%90 / <%10) veya bastır"]
    F -- "Hayır" --> H["Birincil aday olarak tut"]
    E --> I["Satır/sütun toplamlarından çıkarma (residual disclosure) testi"]
    G --> I
    H --> I
    I --> J{"Bastırılmış hücre tek başına çözülebiliyor mu?"}
    J -- "Evet" --> K["İkincil bastırma uygula (2x2 blok veya ek küçük hücre)"]
    K --> I
    J -- "Hayır" --> L["Tek tip etiketle yayımla (SUPPRESSED_K10 / '*')"]
```

---

## 3. Yıllık Anonim Şeffaflık Raporu İçin Standart JSON ve CSV Açık Veri Şeması

Bu şema, [ombudsmanlık modeli](../cozum-tasarimlari/ombudsmanlik-modeli.md) kapsamındaki "Yıllık Anonim Şeffaflık Raporu" ile [kampüs iklim anketi](../araclar-ve-sablonlar/kampus-iklim-anketi.md) sonuçlarını tek, makinece okunabilir ve `k >= 10` uyumlu biçimde yayımlamak için tasarlanmıştır.

### 3.1. Şema Tasarım İlkeleri

- **Sürümleme:** `schema_version` (`semver`, ör. `1.0.0`) zorunludur.
- **Konum ve birim anonimliği:** Gerçek üniversite veya bölüm adı yerine kurum içi tutarlı anonim/küme kodları (veya kurum kendi raporunu yayımlıyorsa yalnızca `n >= 10` üst birim kodları) kullanılır.
- **Ortalama yerine sağlam dağılım ölçüleri:** Ombudsmanlık sürelerinde uç değer etkisini önlemek için `ortalama` yerine **`medyan`, `iqr` (Q3−Q1) ve `p90`** zorunlu tutulur.
- **Tek tip bastırma alanları:** Bastırılmış hücrede sayısal değer `null` (CSV'de `*`) ve `durum = "SUPPRESSED_K10"` olarak yazılır; birincil/ikincil ayrımı dışa aktarılmaz.
- **Kodlama ve biçim:** UTF-8 (BOM'suz), ISO 8601 tarih (`YYYY-MM-DD`), ondalık ayraç nokta (`.`), CSV sütun ayıracı virgül (`,`).
- **Sıfır PII garantisi:** Hiçbir şema alanında ad, e-posta, telefon, TCKN, dosya numarası, tarih-saat damgası veya ham şikâyet metni bulunmaz.

### 3.2. JSON Veri Örneği (`yillik-seffaflik-raporu-ornek.json`, Kurgusal/Anonim Veri)

Aşağıdaki örnekte tüm sayısal toplamlar ve ikincil bastırmalar Bölüm 2.2'deki 2×2 blok ile birebir tutarlıdır:

```json
{
  "schema_version": "1.0.0",
  "rapor_meta": {
    "rapor_id": "RPT-ORNEK-2025-2026",
    "kurum_kodu": "ORNEK-UNIV-001",
    "donem": "2025-2026",
    "yayim_tarihi": "2026-09-15",
    "anonimlik_standardi": "k>=10_birincil_ve_ikincil_bastirma",
    "k_esigi": 10,
    "veri_niteligi": "kurgusal_ornek_veri",
    "lisans": "CC-BY-SA-4.0"
  },
  "ombudsmanlik_ozet": {
    "toplam_basvuru": 183,
    "sla_sureleri_is_gunu": {
      "ilk_alindi_bildirimi": { "hedef": 2, "medyan": 1.5, "iqr": 1.0, "p90": 3.0 },
      "on_degerlendirme": { "hedef": 7, "medyan": 6.0, "iqr": 3.0, "p90": 9.0 },
      "arabuluculuk_kapanis": { "hedef": 20, "medyan": 16.0, "iqr": 7.0, "p90": 24.0 }
    },
    "sonuc_dagilimi": [
      { "kanal": "bilgilendirme_ve_yonlendirme", "sayi": 47, "oran": 0.257, "durum": "PUBLISHED" },
      { "kanal": "onleyici_arabuluculuk_cozum", "sayi": 84, "oran": 0.459, "durum": "PUBLISHED" },
      { "kanal": "resmi_etik_disiplin_yonlendirme", "sayi": 34, "oran": 0.186, "durum": "PUBLISHED" },
      { "kanal": "geri_cekilen_veya_takip_disi", "sayi": 18, "oran": 0.098, "durum": "PUBLISHED" }
    ],
    "kampus_geneli_guvenlik_gostergeleri": {
      "gizlilik_ihlali_bildirimi": { "sayi": null, "aralik": "<10", "durum": "SUPPRESSED_K10" },
      "misilleme_suphesi_bildirimi": { "sayi": 11, "oran_toplam_basvuruya": 0.06, "durum": "PUBLISHED" }
    },
    "eksen_birim_matrisi": [
      { "birim_kodu": "FAK-MUH", "OA": 18, "AA": 11, "AD": 14, "ID": 12, "toplam": 55, "bastirilan_alanlar": [] },
      { "birim_kodu": "FAK-SOS", "OA": 16, "AA": 10, "AD": 13, "ID": 10, "toplam": 49, "bastirilan_alanlar": [] },
      { "birim_kodu": "FAK-SAG", "OA": 14, "AA": null, "AD": null, "ID": 10, "toplam": 41, "bastirilan_alanlar": ["AA", "AD"] },
      { "birim_kodu": "DIGER-ENS", "OA": 12, "AA": null, "AD": null, "ID": 11, "toplam": 38, "bastirilan_alanlar": ["AA", "AD"] }
    ],
    "eksen_toplamlari": { "OA": 60, "AA": 36, "AD": 44, "ID": 43, "toplam": 183 }
  },
  "iklim_anketi_ozet": {
    "arac_surumu": "kampus-iklim-anketi-v0.3",
    "toplam_gecerli_yanit": 253,
    "birim_sonuclari": [
      {
        "birim_kodu": "FAK-MUH",
        "n": 142,
        "katilim_orani": 0.34,
        "durum": "PUBLISHED",
        "boyutlar": {
          "A_degerlendirme_seffafligi": { "ortalama": 3.42, "medyan": 3.60, "sd": 0.88, "iqr": 1.20, "bottom_2_box_oran": 0.19, "cronbach_alpha": 0.84, "mcdonald_omega": 0.86 },
          "B_iletisim_saygi":           { "ortalama": 3.71, "medyan": 3.80, "sd": 0.81, "iqr": 1.00, "bottom_2_box_oran": 0.12, "cronbach_alpha": 0.87, "mcdonald_omega": 0.88 },
          "C_gorev_yuk_emek":           { "ortalama": 3.18, "medyan": 3.20, "sd": 0.96, "iqr": 1.40, "bottom_2_box_oran": 0.27, "cronbach_alpha": 0.81, "mcdonald_omega": 0.83 },
          "D_denetim_guven":            { "ortalama": 2.74, "medyan": 2.80, "sd": 1.02, "iqr": 1.40, "bottom_2_box_oran": 0.38, "cronbach_alpha": 0.86, "mcdonald_omega": 0.87 },
          "E_akran_dijital":            { "ortalama": 3.85, "medyan": 4.00, "sd": 0.76, "iqr": 1.00, "bottom_2_box_oran": 0.09, "cronbach_alpha": 0.79, "mcdonald_omega": 0.81 }
        }
      },
      {
        "birim_kodu": "FAK-SOS",
        "n": 87,
        "katilim_orani": 0.29,
        "durum": "PUBLISHED",
        "boyutlar": {
          "A_degerlendirme_seffafligi": { "ortalama": 3.55, "medyan": 3.60, "sd": 0.82, "iqr": 1.00, "bottom_2_box_oran": 0.14, "cronbach_alpha": 0.83, "mcdonald_omega": 0.85 },
          "B_iletisim_saygi":           { "ortalama": 3.92, "medyan": 4.00, "sd": 0.74, "iqr": 0.80, "bottom_2_box_oran": 0.08, "cronbach_alpha": 0.86, "mcdonald_omega": 0.88 },
          "C_gorev_yuk_emek":           { "ortalama": 3.29, "medyan": 3.40, "sd": 0.90, "iqr": 1.20, "bottom_2_box_oran": 0.22, "cronbach_alpha": 0.80, "mcdonald_omega": 0.82 },
          "D_denetim_guven":            { "ortalama": 2.95, "medyan": 3.00, "sd": 0.95, "iqr": 1.20, "bottom_2_box_oran": 0.31, "cronbach_alpha": 0.85, "mcdonald_omega": 0.86 },
          "E_akran_dijital":            { "ortalama": 4.04, "medyan": 4.20, "sd": 0.69, "iqr": 0.80, "bottom_2_box_oran": 0.06, "cronbach_alpha": 0.78, "mcdonald_omega": 0.80 }
        }
      },
      {
        "birim_kodu": "DIGER-ENS",
        "n": 24,
        "katilim_orani": 0.21,
        "durum": "PUBLISHED",
        "birlestirme_notu": "n<10 olan iki alt enstitu bu kumede birlestirilmistir",
        "boyutlar": {
          "A_degerlendirme_seffafligi": { "ortalama": 3.05, "medyan": 3.00, "sd": 0.99, "iqr": 1.40, "bottom_2_box_oran": 0.29, "cronbach_alpha": null, "mcdonald_omega": null },
          "B_iletisim_saygi":           { "ortalama": 3.31, "medyan": 3.40, "sd": 0.94, "iqr": 1.20, "bottom_2_box_oran": 0.21, "cronbach_alpha": null, "mcdonald_omega": null },
          "C_gorev_yuk_emek":           { "ortalama": 2.84, "medyan": 2.80, "sd": 1.01, "iqr": 1.40, "bottom_2_box_oran": 0.38, "cronbach_alpha": null, "mcdonald_omega": null },
          "D_denetim_guven":            { "ortalama": 2.41, "medyan": 2.40, "sd": 0.98, "iqr": 1.20, "bottom_2_box_oran": 0.50, "cronbach_alpha": null, "mcdonald_omega": null },
          "E_akran_dijital":            { "ortalama": 3.48, "medyan": 3.60, "sd": 0.85, "iqr": 1.00, "bottom_2_box_oran": 0.17, "cronbach_alpha": null, "mcdonald_omega": null }
        }
      }
    ],
    "tekrarlayan_yapisal_kok_nedenler": [
      { "oruntu_kodu": "ID-01", "basvuru_sayisi": 29, "durum": "PUBLISHED", "duzeltici_eylem": "Gorev ve burs yenileme kosullarinin donem basi yazili ilani" },
      { "oruntu_kodu": "OA-02", "basvuru_sayisi": 24, "durum": "PUBLISHED", "duzeltici_eylem": "Rubrik ve itiraz gerekcesi standardi pilotu" },
      { "oruntu_kodu": "AA-03", "basvuru_sayisi": 14, "durum": "PUBLISHED", "duzeltici_eylem": "Yazarlik katki beyani formunun zorunlu kilinmasi" }
    ]
  }
}
```

> **Not:** Küçük örneklemde (`DIGER-ENS`, `n = 24`) güvenilirlik katsayıları (`cronbach_alpha`, `mcdonald_omega`) örnekleme hatası yüksek olacağından `null` bırakılır ve güvenirlik yalnızca kampüs geneli/büyük birimlerde (`n >= 50` tercihen `n >= 100`) raporlanır.

### 3.3. JSON Schema (Draft 2020-12) Doğrulama Özeti

Otomatik doğrulama için temel kısıtlar:

| Alan Yolu | Tip | Kısıt | Açıklama |
| :--- | :--- | :--- | :--- |
| `schema_version` | `string` | `^\d+\.\d+\.\d+$` | Semantik şema sürümü |
| `rapor_meta.k_esigi` | `integer` | `minimum: 10` | `k >= 10` alt sınırı zorunludur |
| `ombudsmanlik_ozet.eksen_birim_matrisi[].OA/AA/AD/ID` | `integer \| null` | `null` veya `minimum: 10` | **Otomatik kapı:** `1..9` arası tam sayı şema doğrulamasından geçemez |
| `iklim_anketi_ozet.birim_sonuclari[].n` | `integer` | `minimum: 10` | 10'un altında birim kaydı yayımlanamaz |
| `boyutlar.*.ortalama / medyan` | `number` | `1.00 .. 5.00` | 5'li Likert aralığı |
| `boyutlar.*.bottom_2_box_oran` | `number` | `0.00 .. 1.00` | 1–2 puan verenlerin oranı |
| `*.durum` | `enum` | `PUBLISHED`, `SUPPRESSED_K10` | Tek tip bastırma etiketi |

### 3.4. Standart CSV Şemaları (Kurgusal/Anonim Örnek)

Açık veri yeniden kullanımını kolaylaştırmak için yıllık rapor **iki düzleştirilmiş (*tidy*) CSV tablosu** olarak yayımlanır:

#### (a) `ombudsmanlik_eksen_ozet.csv`

```csv
donem,birim_kodu,eksen_kodu,basvuru_sayisi,durum
2025-2026,FAK-MUH,OA,18,PUBLISHED
2025-2026,FAK-MUH,AA,11,PUBLISHED
2025-2026,FAK-MUH,AD,14,PUBLISHED
2025-2026,FAK-MUH,ID,12,PUBLISHED
2025-2026,FAK-SOS,OA,16,PUBLISHED
2025-2026,FAK-SOS,AA,10,PUBLISHED
2025-2026,FAK-SOS,AD,13,PUBLISHED
2025-2026,FAK-SOS,ID,10,PUBLISHED
2025-2026,FAK-SAG,OA,14,PUBLISHED
2025-2026,FAK-SAG,AA,*,SUPPRESSED_K10
2025-2026,FAK-SAG,AD,*,SUPPRESSED_K10
2025-2026,FAK-SAG,ID,10,PUBLISHED
2025-2026,DIGER-ENS,OA,12,PUBLISHED
2025-2026,DIGER-ENS,AA,*,SUPPRESSED_K10
2025-2026,DIGER-ENS,AD,*,SUPPRESSED_K10
2025-2026,DIGER-ENS,ID,11,PUBLISHED
```

#### (b) `kampus_iklim_boyut_ozet.csv`

```csv
donem,birim_kodu,n,katilim_orani,boyut_kodu,ortalama,medyan,sd,iqr,bottom_2_box_oran,risk_bandi,durum
2025-2026,FAK-MUH,142,0.34,A,3.42,3.60,0.88,1.20,0.19,orta_izleme,PUBLISHED
2025-2026,FAK-MUH,142,0.34,B,3.71,3.80,0.81,1.00,0.12,orta_izleme,PUBLISHED
2025-2026,FAK-MUH,142,0.34,C,3.18,3.20,0.96,1.40,0.27,orta_izleme_alt_grup_uyarisi,PUBLISHED
2025-2026,FAK-MUH,142,0.34,D,2.74,2.80,1.02,1.40,0.38,yuksek_risk,PUBLISHED
2025-2026,FAK-MUH,142,0.34,E,3.85,4.00,0.76,1.00,0.09,orta_izleme,PUBLISHED
2025-2026,FAK-SOS,87,0.29,A,3.55,3.60,0.82,1.00,0.14,orta_izleme,PUBLISHED
2025-2026,FAK-SOS,87,0.29,B,3.92,4.00,0.74,0.80,0.08,orta_izleme,PUBLISHED
2025-2026,FAK-SOS,87,0.29,C,3.29,3.40,0.90,1.20,0.22,orta_izleme,PUBLISHED
2025-2026,FAK-SOS,87,0.29,D,2.95,3.00,0.95,1.20,0.31,yuksek_risk,PUBLISHED
2025-2026,FAK-SOS,87,0.29,E,4.04,4.20,0.69,0.80,0.06,dusuk_risk,PUBLISHED
2025-2026,DIGER-ENS,24,0.21,A,3.05,3.00,0.99,1.40,0.29,orta_izleme_alt_grup_uyarisi,PUBLISHED
2025-2026,DIGER-ENS,24,0.21,B,3.31,3.40,0.94,1.20,0.21,orta_izleme,PUBLISHED
2025-2026,DIGER-ENS,24,0.21,C,2.84,2.80,1.01,1.40,0.38,yuksek_risk,PUBLISHED
2025-2026,DIGER-ENS,24,0.21,D,2.41,2.40,0.98,1.20,0.50,yuksek_risk,PUBLISHED
2025-2026,DIGER-ENS,24,0.21,E,3.48,3.60,0.85,1.00,0.17,orta_izleme,PUBLISHED
```

---

## 4. Mevcut Depo Tutarlılık ve Kalite Denetim Notu

Bu bölüm, mevcut depo dosyaları (`kampus-iklim-anketi.md`, `ombudsmanlik-modeli.md`, `kontroller.py`, `README.md`, `kalite-ve-gizlilik-kontrol.yml`, `vaka-taksonomisi/README.md`, `kaynakca/resmi-raporlar-ve-makaleler.md`) incelenerek ve `python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py` çalıştırılarak elde edilen **gerçek bulgulara** dayanır. Bu görev kapsamında mevcut hiçbir dosya değiştirilmemiştir.

### 4.1. Güçlü Yönler

1. **Doğrulama aracı sıfır hatayla çalışıyor:** `kontroller.py` yerel ortamda çalıştırıldığında 4 kontrolün tamamı (`Dosya adlari`, `PII / Gizlilik taramasi`, `Markdown baglanti ve anchor kontrolu`, `YAML yapi kontrolu`) `0 hata` ile geçmektedir.
2. **Türkçe Unicode anchor ve TCKN sağlama zekâsı:** `kontroller.py` içinde Türkçe `'İ'` dönüşümündeki birleşik nokta (`\u0307`) temizliği, kod bloklarının link taramasından hariç tutulması ve `is_valid_tckn` ile algoritma tabanlı TCKN doğrulaması oldukça temiz yazılmıştır.
3. **CI en az ayrıcalık ilkesi:** `.github/workflows/kalite-ve-gizlilik-kontrol.yml` içinde `permissions: contents: read` tanımlıdır ve harici bağımlılık riski bulunmamaktadır.
4. **Çapraz disiplin ve taksonomi bütünlüğü:** Dört ilişki ekseni (`OA`, `AA`, `AD`, `ID`) `README.md`, `vaka-taksonomisi/README.md` (toplam 22 örüntü kodu: `OA-01..06`, `AA-01..06`, `AD-01..05`, `ID-01..05`) ve `ombudsmanlik-modeli.md` arasında tutarlı biçimde kullanılmaktadır.
5. **Bilimsel dürüstlük ve hukuki ihtiyat:** `kaynakca/resmi-raporlar-ve-makaleler.md` sahte DOI/doğrulanmamış istatistik yasağını açıkça koymakta; `README.md` güncel `2025/3` sayılı Cumhurbaşkanlığı Genelgesi'ne ve açık bir hukuki uyarı notuna yer vermektedir.
6. **Gizlilik odaklı anket tasarımı:** `kampus-iklim-anketi.md` en baştan tekilleştirici kesişimleri toplamama, `n >= 10` alt eşiği ve ham veriyi bağımsız analiz ekibiyle sınırlama ilkelerini içermektedir.

### 4.2. Geliştirilebilir Noktalar ve Tespit Edilen Boşluklar

| Öncelik | Dosya / Bileşen | Somut Tespit | Önerilen İyileştirme |
| :---: | :--- | :--- | :--- |
| **Yüksek** | `araclar-ve-sablonlar/dogrulama-araclari/kontroller.py` (satır 146) | `check_pii` yalnızca `.md`, `.yml`, `.yaml` uzantılarını tarıyor. Açık veri şeması veya örnek veri dosyaları (`.json`, `.csv`, `.tsv`, `.txt`) eklendiğinde PII taraması bunları **sessizce atlayacaktır**. | İleride PII tarama kapsamına `.json`, `.csv`, `.tsv`, `.txt` (ve isteğe bağlı olarak `k >= 10` hücre kontrolü) eklenmeli. |
| **Yüksek** | `.github/workflows/kalite-ve-gizlilik-kontrol.yml` + `kontroller.py` (satır 205–244) | CI iş akışı Python 3.12'yi `PyYAML` kurmadan çalıştırıyor. Bu nedenle GitHub Actions'ta `check_yaml_files` her zaman yalnızca regex tabanlı temel anahtar kontrolünü çalıştırıyor; girinti veya liste sözdizimi hataları kaçabilir. | CI'a `PyYAML` kurulumu veya ayrılmış YAML doğrulama adımı eklenmesi değerlendirilmeli. |
| **Yüksek** | `araclar-ve-sablonlar/kampus-iklim-anketi.md` (Bölüm 1 ve 3) | `n < 10` birincil birleştirmeyi tanımlıyor; ancak **ikincil (tamamlayıcı) bastırma**, **açık uçlu sorularda (26–28) PII/tematik eşik**, **homojenlik riski** ve ortalama yanında **SD / IQR / Bottom-2-Box** göstergeleri yer almıyor. | Bu belgenin Bölüm 1 ve 2'sindeki protokoller ankete entegre edilmeli. |
| **Orta** | `araclar-ve-sablonlar/kampus-iklim-anketi.md` (satır 3 & 16) | Giriş metni "25 maddelik" diyor (kapalı uçlu sayısı doğru) ancak toplamda 3 de isteğe bağlı açık uçlu soru (26–28) var. Ayrıca tüm kapalı uçlu maddeler pozitif yönlüdür (onaylama yanlılığı riski) ve `R1` Suskunluk Sarmalı referansı tıklanabilir göreli link değil. | Giriş "25 kapalı uçlu + 3 açık uçlu" diye netleştirilmeli, `R1` ifadesi `geri-bildirim-donguleri.md` dosyasına bağlanmalı ve pilot aşamasında ters/dikkat maddesi test edilmeli. |
| **Orta** | `cozum-tasarimlari/ombudsmanlik-modeli.md` (satır 39–50) | Yıllık rapor içeriğinde **ortalama** süreler isteniyor (küçük örneklemde uç değerlerden ciddi biçimde etkilenir). KPI'daki "başvuru kanalına güven" ifadesi anketin belirli bir madde koduyla (`D-16..D-20`) birebir eşleştirilmemiş; "aynı birimde tekrarlayan başvuru sayısı" göstergesi ise küçük birimlerde `n >= 10` ile gerilim yaratabilir. | Süreler `medyan / IQR / P90` olarak güncellenmeli, anket maddeleri kodlanmalı ve tekrarlayan başvuru KPI'ı kamuya açık raporda yalnızca `n >= 10` birimler için veya oran/bant olarak tanımlanmalı. |
| **Orta** | `araclar-ve-sablonlar/dogrulama-araclari/kontroller.py` (satır 32, 124, 179) | `PHONE_RE` yalnızca Türkiye cep telefonu (`05xx`) biçimlerini yakalıyor; sabit hat (`02xx/03xx/04xx`) veya parantezli `+90 (532)...` kalıpları kapsam dışı. `strip_code_fences` kapanış çiti uzunluğunu açılış çitiyle karşılaştırmıyor (CommonMark kuralı). `LINK_RE` iç içe parantezli veya referans stili (`[metin][ref]`) bağlantıları desteklemiyor. | RegEx kapsamları ve birim testleri eklenerek kenar durumları güçlendirilmeli. |
| **Düşük** | `README.md` (satır 136–184 & 152) | Depo yapısı ağacı şu an `arastirmalar/` dizinini ve bu raporu içermiyor (bu görevde başka dosya düzenlenmediği için beklenen durum). Ayrıca `kampus-iklim-anketi.md` açıklaması yalnızca "25 maddelik" olarak geçiyor; CI açıklaması ise tam YAML ayrıştırması yapıldığı izlenimini verebilir. | Faz 3 kapsamında `arastirmalar/` dizini `README.md` ağacına eklenmeli ve CI/anket açıklamaları güncellenmeli. |
| **Düşük** | `kaynakca/resmi-raporlar-ve-makaleler.md` | Leymann tipolojisi yer almakla birlikte psikometrik ölçek doğrulama kaynakları (NAQ-R, Türkçe uyarlamaları, yükseköğretim iklim anketi doğrulama çalışmaları ve istatistiksel ifşa kontrolü kaynakları) henüz eklenmemiş. | Doğrulanmış DOI/URL kontrolleriyle Bölüm 3'e eklenmesi Faz 3'ü güçlendirir. |

---

## 5. Kaynakça ve Doğrulama Çerçevesi

Bu belgede atıf yapılan temel metodolojik ve psikometrik referanslar:

- **Aydın, O., & Öcel, H. (2009).** *İşyeri Zorbalığı Ölçeği: Geçerlik ve Güvenirlik Çalışması.* *Türk Psikoloji Yazıları*, 12(24), 94–103. (NAQ-R Türkçe uyarlaması; $N = 100$, tek faktör, $\alpha = .88$, test-tekrar test $r = .80$.)
- **Einarsen, S., Hoel, H., & Notelaers, G. (2009).** *Measuring exposure to bullying and harassment at work: Validity, factor structure and psychometric properties of the Negative Acts Questionnaire-Revised.* *Work & Stress*, 23(1), 24–44. (22 madde, 3 faktör, $N = 5\,288$, $\alpha = .90$.)
- **Hu, L., & Bentler, P. M. (1999).** *Cutoff criteria for fit indexes in covariance structure analysis: Conventional criteria versus new alternatives.* *Structural Equation Modeling*, 6(1), 1–55. ($\text{CFI/TLI} \ge .95$, $\text{RMSEA} \le .06$, $\text{SRMR} \le .08$ birleşik değerlendirme ölçütleri.)
- **Karaahmet, E., Kiran, S., Atik, L., vd. (2013).** *İş Yerinde Yıldırmaya Maruz Kalımı Ölçmek İçin Kullanılan Olumsuz Davranışlar Anketi Türkçe Formunun (NAQ-TR) Güvenilirliği.* *Anadolu Psikiyatri Dergisi*, 14(3), 275–282. ($N = 456$, 4 faktör, $\alpha = .912$.)
- **Leymann, H. (1990'lar).** *Leymann Inventory of Psychological Terror (LIPT-45).* (45 madde, 5 boyut, haftada en az 1 / en az 6 ay süreklilik ölçütü.)
- **Önder & Cemaloğlu (2025).** *Academic Mobbing Scale.* (Türkiye yükseköğretim kurumlarına özgü 32 madde, 6 faktör, genel $\alpha = .95$.)
- **Yaman & Cemaloğlu.** *Mobbing Scale.* (23 madde, 4 faktör, alt boyut $\alpha = .77\text{–}.91$.)
- **İstatistiksel İfşa Kontrolü (SDC) Pratikleri:** Yükseköğretim iklim anketlerinde `k >= 10` anonimlik eşiği, birincil küçük hücre bastırma ve toplamlar üzerinden çıkarma sızıntısını önleyen ikincil (tamamlayıcı) bastırma yaklaşımları.
- **İlgili depo belgeleri:** [README.md](../README.md) · [kampus-iklim-anketi.md](../araclar-ve-sablonlar/kampus-iklim-anketi.md) · [ombudsmanlik-modeli.md](../cozum-tasarimlari/ombudsmanlik-modeli.md) · [kontroller.py](../araclar-ve-sablonlar/dogrulama-araclari/kontroller.py) · [geri-bildirim-donguleri.md](../kok-neden-analizi/nedensellik-diyagramlari/geri-bildirim-donguleri.md) · [resmi-raporlar-ve-makaleler.md](../kaynakca/resmi-raporlar-ve-makaleler.md)
