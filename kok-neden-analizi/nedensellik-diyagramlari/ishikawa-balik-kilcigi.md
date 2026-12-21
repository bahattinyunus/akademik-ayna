# Ishikawa (Balık Kılçığı) Diyagramı: Üniversitelerde Mobbingin Kök Nedenleri

Ishikawa diyagramı, bir sorunu tek bir suçluya indirgemek yerine birbirinden beslenen neden kategorilerine ayırmayı sağlar. Aşağıdaki şema, yükseköğretim kurumlarında mobbingin ortaya çıkmasını ve sürmesini besleyen altı ana kategoriyi özetler.

```mermaid
flowchart LR
    subgraph C1["1. Yönetim ve Denetim"]
        C1A["Çıkar çatışmalı inceleme"]
        C1B["Cezasızlık algısı"]
        C1C["Bağımsız ombudsman eksikliği"]
    end

    subgraph C2["2. Mevzuat ve Prosedür"]
        C2A["Danışman değiştirme sürtünmesi"]
        C2B["Belirsiz görev tanımları"]
        C2C["Uzayan ve izlenmeyen süreçler"]
    end

    subgraph C3["3. Teşvik ve Değerlendirme"]
        C3A["Yalnızca nicel yayın/fon baskısı"]
        C3B["Sözleşmeli statü kırılganlığı"]
        C3C["Mentorluk emeğinin ödüllendirilmemesi"]
    end

    subgraph C4["4. Kültür ve Hiyerarşi"]
        C4A["Kuşaklararası aktarım"]
        C4B["Devrecilik ve klikleşme"]
        C4C["Seyirci etkisi ve sessizlik"]
    end

    subgraph C5["5. Bilgi ve Şeffaflık"]
        C5A["Önceden ilan edilmemiş rubrikler"]
        C5B["Gerekçesiz not/jüri kararları"]
        C5C["Hak ve süreç bilgi asimetrisi"]
    end

    subgraph C6["6. Dijital ve İletişim"]
        C6A["Kapalı mesajlaşma grupları"]
        C6B["Yazılı kayıt kültürünün zayıflığı"]
        C6C["Çevrim içi ifşa ve linç riski"]
    end

    C1 --> E["Sonuç: Sistematik Mobbing ve Suskunluk"]
    C2 --> E
    C3 --> E
    C4 --> E
    C5 --> E
    C6 --> E
```

## Kategori Bazlı Kök-Etki Özeti

| Kategori | Temel Kök Neden | Tipik Görünüm | Birincil Müdahale Aracı |
| :--- | :--- | :--- | :--- |
| **1. Yönetim ve Denetim** | İnceleme mercilerinin aynı hiyerarşik ağ içinde yer alması | Başvuruların sonuçsuz kalması, misilleme kaygısı | [Ombudsmanlık Modeli](../../cozum-tasarimlari/ombudsmanlik-modeli.md) |
| **2. Mevzuat ve Prosedür** | Çıkış yollarının yüksek maliyetli ve belirsiz olması | Tez kilidi, evrak kayıtsızlığı, belirsiz görevlendirme | [Eş-Danışmanlık Protokolü](../../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md), [Başvuru Yol Haritası](../../hukuki-ve-idari-rehber/basvuru-yol-haritasi.md) |
| **3. Teşvik ve Değerlendirme** | Çıktı odaklı baskının insan odaklı standartları ezmesi | Aşırı iş yükü, haksız yazarlık, kırılgan burs/sözleşme | [Kampüs İklim Anketi](../../araclar-ve-sablonlar/kampus-iklim-anketi.md), yazılı yazarlık/görev protokolleri |
| **4. Kültür ve Hiyerarşi** | Geçmişte yaşanan baskının otorite normu olarak devredilmesi | Devrecilik, kamusal aşağılama, tanıkların susması | [Topluluk Davranış Kuralları](../../cozum-tasarimlari/topluluk-davranis-kurallari.md) |
| **5. Bilgi ve Şeffaflık** | Değerlendirme ve kaynaklara erişimde keyfilik | Rubriksiz puanlama, not/çıkmış soru tekeli | [Şeffaf Değerlendirme Rubriği](../../cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md), [Açık Kaynak Arşiv](../../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) |
| **6. Dijital ve İletişim** | Resmi iletişimle kapalı akran gruplarının karışması | Kapalı gruplarda hedef gösterme, sözlü/örtük baskı | [Olay Günlüğü](../../araclar-ve-sablonlar/olay-gunlugu-sablonu.md), [Delil ve KVKK Rehberi](../../hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md) |
