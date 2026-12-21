# Anonim Kampüs İklim Anketi (Erken Uyarı Aracı)

![Açık arşiv ve sağlıklı kampüs iklimi illüstrasyonu](../gorseller/acik-arsiv-ve-kampus-iklimi.jpg)

Tekil ihbar kanalları misilleme kaygısı nedeniyle çoğu zaman yetersiz kalır ([`R1` Suskunluk Sarmalı](../kok-neden-analizi/nedensellik-diyagramlari/geri-bildirim-donguleri.md)). Bu anket, **bireyleri değil birimlerdeki yapısal risk eğilimlerini** görünür kılmak için tasarlanmış **25 kapalı uçlu Likert maddesi + 3 isteğe bağlı açık uçlu sorudan** oluşan anonim bir ölçüm havuzudur.

## 1. Anonimlik ve Gizlilik Güvenceleri

- **Asgari raporlama eşiği (`n >= 10`) ve ikincil bastırma:** Yanıt sayısı 10'un altında olan birim, alt sınıf veya ekipler ayrı ayrı raporlanmaz; üst birime (ör. fakülte/enstitü) birleştirilir. Tek bir birimin bastırılması toplamdan çıkarma yoluyla sızıntı üretebileceğinden, en küçük ikinci birim de **ikincil (tamamlayıcı) bastırmaya** (`SUPPRESSED_SECONDARY`) alınır (bkz. [Ölçüm Metodolojisi ve Açık Veri Standardı](../arastirmalar/olcum-metodolojisi-ve-acik-veri-standardi.md)).
- **Açık uçlu metin koruması (`k >= 10`):** Açık uçlu yanıtlar ham hâlde yayımlanmaz; yalnızca en az 10 katılımcıda tekrarlayan temalar anonim özet olarak aktarılır.
- **Tekilleştirici veri toplamama:** Ad-soyad, e-posta, IP adresi, öğrenci numarası veya tek kişiyi işaret edebilecek "program + yıl + danışman + cinsiyet" kesişimleri sorulmaz.
- **Veri erişimi:** Ham veriye yalnızca hiyerarşiden bağımsız analiz ekibi (ör. [ombudsmanlık ofisi](../cozum-tasarimlari/ombudsmanlik-modeli.md)) erişir; birim yöneticileri yalnızca toplulaştırılmış skorları görür.

## 2. Ölçek Yapısı

Tüm kapalı uçlu maddeler **5'li Likert ölçeği** ile puanlanır:
`1 = Kesinlikle Katılmıyorum` · `2 = Katılmıyorum` · `3 = Kararsızım` · `4 = Katılıyorum` · `5 = Kesinlikle Katılıyorum`

*(Tüm maddeler pozitif yönde kurulmuştur; düşük puan daha yüksek yapısal risk sinyali anlamına gelir.)*

### Boyut A: Değerlendirme ve Karar Şeffaflığı
1. Ders, proje veya görev performansımın değerlendirme ölçütleri dönem/süreç başında açıkça paylaşılır.
2. Not veya performans geri bildirimleri nesnel ölçütlere dayanır ve gerekçesi anlaşılır biçimde açıklanır.
3. Sınav, proje veya değerlendirme sonuçlarına itiraz ettiğimde çekince duymadan gerekçeli yanıt alabilirim.
4. Kaynak, burs, laboratuvar veya ekipman erişimi herkese aynı yazılı kurallarla uygulanır.
5. Karar alma süreçleri kapalı gruplar yerine şeffaf ve izlenebilir kanallarda yürütülür.

### Boyut B: İletişim Kültürü ve Saygı
6. Toplantı, ders ve laboratuvar ortamlarında eleştiriler kişiliğe değil fikre veya işe yöneltilir.
7. Fikir ayrılığı yaşadığımda veya soru sorduğumda küçümseme ya da kamusal aşağılama yaşamam.
8. Kişisel sınırlarıma ve makul dinlenme/mesai saatlerime saygı gösterilir.
9. Birimimde yeni katılanlara veya alt dönemlere kıdem temelli baskı (devrecilik) uygulanmaz.
10. Hata bildirmek cezalandırılmadan yapıcı bir iyileştirme fırsatı olarak ele alınır.

### Boyut C: Görev, Yük ve Emek Adaleti
11. Görev ve sorumluluk tanımlarım yazılı, net ve rolümle uyumludur.
12. Benden eğitim, araştırma veya iş tanımım dışındaki kişisel/kapsam dışı işler beklenmez.
13. İş veya proje yükü ekip/birim içinde adil ve şeffaf ölçütlerle dağıtılır.
14. Ürettiğim akademik, teknik veya proje emeğinin katkısı/yazarlığı adil biçimde teslim edilir.
15. Süreli sözleşme, burs veya değerlendirme koşullarım önceden bilinir ve belirsizlik baskı aracı olarak kullanılmaz.

### Boyut D: Denetim, Güvenlik ve Başvuru Kanalları
16. Bir sorun yaşadığımda hangi kurumsal veya bağımsız başvuru kanalına gideceğimi biliyorum.
17. Bir başvuru yaptığımda kimliğimin ve gizliliğimin korunacağına güveniyorum.
18. Başvuru veya itiraz sonrasında not, tez, görev veya kadro üzerinden misilleme görmeyeceğime inanıyorum.
19. Kurumsal şikâyet ve taleplerin çıkar çatışması gözetilerek tarafsız incelendiğini düşünüyorum.
20. Başka birinin uğradığı olumsuz davranışa tanık olduğumda güvenle destek veya bildirim kanalına yönelebilirim.

### Boyut E: Akran İklimi ve Dijital Ortam
21. Ders notları, çalışma rehberleri ve ekip bilgilerine belirli bir gruba üye olmadan eşit erişebiliyorum.
22. Öğrenci kulüpleri ve proje takımlarında görev dağılımı ve kararlar şeffaf yürütülür.
23. Mesajlaşma grupları ve çevrim içi çalışma kanallarında dışlama veya hedef gösterme yaşanmaz.
24. Resmi duyurular yalnızca kapalı sohbet gruplarında değil, herkesin eriştiği kurumsal kanallarda paylaşılır.
25. Akademik/sosyal ortamlarda kendimi güvende ve topluluğun eşit bir parçası olarak hissediyorum.

### Açık Uçlu Yapısal Sorular (Kişi Adı Vermeden)
26. *(İsteğe bağlı)* Bu birimde adaleti ve güveni en çok zedelediğini düşündüğünüz **yapısal** sorun nedir? *(Lütfen kişi adı veya kimliği açığa çıkarıcı ayrıntı yazmayın.)*
27. *(İsteğe bağlı)* Hangi süreçte (ör. not itirazı, danışmanlık, görev dağılımı, kulüp işleyişi) daha fazla şeffaflık sağlanmasını önerirsiniz?
28. *(İsteğe bağlı)* Birim içi iklimin güçlenmesi için önümüzdeki dönem atılabilecek tek bir somut adım ne olurdu?

## 3. Risk Skoru Hesaplama ve Eylem Eşikleri

Her boyut için ortalama skor $S \in [1, 5]$ hesaplanır. Çarpık dağılımlarda riski gizlememek için ortalama tek başına raporlanmaz; yanında **standart sapma (`SD`)**, **medyan**, **çeyrekler arası aralık (`IQR`)**, **düşük uç oranı (`Bottom-2-Box`: `1` veya `2` seçenlerin yüzdesi)** ve güvenirlik için **Cronbach alfa (`α`)** birlikte izlenir. Bu hesaplamaları otomatik yapmak için sıfır bağımlılıklı [iklim_analiz.py](./acik-veri-ve-hesaplayicilar/README.md) aracını kullanabilirsiniz.

| Ortalama Skor ($S$) | Risk Düzeyi | Önerilen Kurumsal Aksiyon |
| :---: | :--- | :--- |
| **4.00 – 5.00** | Düşük risk (sağlıklı) | Mevcut iyi uygulamaları belgele ve diğer birimlerle paylaş. |
| **3.00 – 3.99** | Orta / İzleme | İlgili boyutta (ör. rubrik ilanı, açık arşiv) hedefe yönelik iyileştirme planı uygula; 6 ay sonra yeniden ölç. |
| **2.00 – 2.99** | Yüksek risk | Bağımsız ombudsman/komisyon eşliğinde gizli odak grup görüşmeleri yap, prosedür denetimi ve eğitim başlat. |
| **1.00 – 1.99** | Kritik sistemik sinyal | Üst yönetim ve bağımsız kurul müdahalesi, geçici koruyucu izleme tedbirleri ve yapısal yeniden tasarım (ör. zorunlu eş-danışmanlık, dış jüri). |
