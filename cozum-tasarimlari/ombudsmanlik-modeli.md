# Bağımsız Kampüs Ombudsmanlığı Tasarım Modeli

![Bağımsız kampüs ombudsmanlığı pavyonu illüstrasyonu](../gorseller/cozum-mimarisi-ombudsman.jpg)

Mevcut disiplin ve etik süreçleri çoğu zaman hiyerarşik yapıya gömülü olduğundan çıkar çatışması riskini artırır. Bu belge, üniversitelerin mevcut idari yapıları içinde uyarlayabileceği bağımsız arabuluculuk ve erken çözüm ofisi için uygulanabilir bir tasarım modeli sunar.

## Organizasyon ve Raporlama Mimarisi

```mermaid
flowchart TD
    S["Üniversite Senatosu / Mütevelli Heyeti"] --> K["Karma Denetim Kurulu (akademik + idari + öğrenci + dış gözlemci)"]
    K --> O["Bağımsız Kampüs Ombudsmanlık Ofisi"]
    O --> R1["Önleyici Kanal: Gizli Danışma ve Arabuluculuk"]
    O --> R2["Resmî Yönlendirme: Yapılandırılmış Dosya İletimi"]
    O --> R3["Yıllık Anonim Şeffaflık Raporu (kamuya açık)"]

    B["Bölüm / Fakülte / Enstitü Yönetimi"] -. "doğrudan talimat veremez" .- O
    R2 --> E["Etik / Disiplin Kurulu veya Üst Yargı/Denetim Bilgilendirmesi"]
```

## Temel İlkeler

1. **Hiyerarşik Bağımsızlık:** Ofis, şikâyet edilen bölüm veya fakülte yönetimine değil; doğrudan Senato/Mütevelli Heyeti tarafından belirli süreliğine seçilen karma bir kurula raporlar. Yıllık faaliyet raporu kamuoyuna anonim olarak açıklanır.
2. **Gizlilik ve Misilleme Koruması:** Görüşme kayıtları ilgisiz akademik birimlerle paylaşılmaz. Başvuru sahibinin not, tez, görevlendirme veya sözleşme süreçlerinde olağan dışı bir değişiklik görülmesi hâlinde geçici izleme tedbiri devreye alınır.
3. **Çift Kanallı Müdahale:**
   - *Resmî olmayan (önleyici) kanal:* İletişim kopukluğunu giderme, tarafların rızasıyla arabuluculuk, prosedür ve hak bilgilendirmesi.
   - *Resmî yönlendirme kanalı:* Ağır ihlal, ayrımcılık veya tekrarlayan örüntü tespitinde yetkili etik/disiplin mercilerine yapılandırılmış dosya yönlendirmesi.
4. **Çıkar Çatışmasında Çekilme:** Şikâyet edilen kişi veya birimle doğrudan bağı bulunan temsilci/uzman ilgili incelemeden otomatik olarak çekilir.

## Hizmet Süre Taahhütleri (Örnek SLA)

| Adım | Hedef Süre | Çıktı |
| :--- | :--- | :--- |
| İlk alındı bildirimi | 2 iş günü | Gizli takip numarası ve hak/süreç özeti |
| Ön değerlendirme ve kanal yönlendirmesi | 7 iş günü | Arabuluculuk, bilgi talebi veya resmi yönlendirme kararı |
| Önleyici arabuluculuk oturumları | 20 iş günü | Tarafların mutabakat özeti veya kapanış/yönlendirme notu |
| Misilleme kontrol takibi | 60 ve 180. gün | Başvuru sahibiyle kısa anonim güven/süreç kontrolü |

## Yıllık Anonim Şeffaflık Raporu İçeriği

Kişi veya küçük birim adı ifşa edilmeden (`k >= 10` birincil ve ikincil bastırma eşiği gözetilerek) her yıl yayımlanacak başlıklar (örnek makinece okunabilir şema için bkz. [acik-veri-ve-hesaplayicilar](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/README.md)):
- Eksen bazlı başvuru sayıları (`OA`, `AA`, `AD`, `ID`)
- Ön değerlendirme ve sonuçlandırma sürelerinin dağılımı (ortalama yanında **medyan, `IQR` ve `P90`**)
- Arabuluculukla çözülen / resmi kurullara yönlendirilen dosya oranları
- Tekrarlayan yapısal kök nedenler ve yönetimden talep edilen düzeltici önlemler

## Ölçülebilir Başarı Göstergeleri (KPI)

- İlk yanıt ve ön değerlendirme süreleri (ortalama, **medyan, `IQR` ve `P90`**)
- Anonim [kampüs iklim anketinde](../araclar-ve-sablonlar/kampus-iklim-anketi.md) "başvuru kanalına güven" (madde 16–20) skoru değişimi
- Aynı birimde tekrarlayan başvuru sayısı (yalnızca `n >= 10` eşiği sağlanan üst birimlerde, aksi hâlde bastırılarak)
- Gizlilik ihlali veya misilleme şikâyeti sayısı
