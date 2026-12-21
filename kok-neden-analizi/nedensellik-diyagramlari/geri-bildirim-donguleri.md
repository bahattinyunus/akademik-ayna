# Sistem Geri Bildirim Döngüleri (Pekiştirici ve Dengeleyici Dinamikler)

![Suskunluk sarmalından şeffaflığa köprü illüstrasyonu](../../gorseller/suskunluk-sarmali.jpg)

Mobbing bir kez oluştuğunda kendi kendini besleyen **pekiştirici döngüler (`R`)** üzerinden derinleşir. Kalıcı çözüm ise semptomları geçici olarak bastırmak değil, bu döngüleri kıran **dengeleyici mekanizmaları (`B`)** devreye almaktır.

## 1. Pekiştirici Döngüler (Sorunu Büyüten Yapılar)

### R1: Suskunluk Sarmalı ve Cezasızlık Algısı

```mermaid
flowchart LR
    A["Belirsiz kurallar ve çıkar çatışmalı denetim"] --> B["Misilleme kaygısı ve düşük şikâyet beklentisi"]
    B --> C["Başvuru yapılmaması / tanık sessizliği"]
    C --> D["Yönetimin sorunu 'münferit' veya 'yok' sayması"]
    D --> E["Düşük davranış maliyeti ve tekrarlayan baskı"]
    E --> B
```

### R2: Kuşaklararası Aktarım Döngüsü

```mermaid
flowchart LR
    A["Otoriter ve aşağılayıcı mentorluk deneyimi"] --> B["Baskının 'pişme süreci' olarak içselleştirilmesi"]
    B --> C["Yeni kuşağın yetki aldığında aynı kalıbı uygulaması"]
    C --> D["İtirazın 'saygısızlık' olarak kodlanması"]
    D --> A
```

### R3: Devrecilik ve Kaynak Tekeli Döngüsü

```mermaid
flowchart LR
    A["Ortak açık arşivin bulunmaması"] --> B["Bilginin kapalı gruplarda / kliklerde toplanması"]
    B --> C["Erişimin sadakat ve kıdem onayına bağlanması"]
    C --> D["Dışarıda kalanların dezavantajlı hâle gelmesi"]
    D --> E["Üst dönem bağımlılığının artması"]
    E --> B
```

## 2. Dengeleyici Müdahale Döngüleri (Sorunu Kıran Tasarımlar)

### B1: Bağımsız Ombudsmanlık ve Erken Uyarı Döngüsü

```mermaid
flowchart LR
    A["Anonim iklim anketi ve bağımsız ombudsman"] --> B["Birim bazlı risk sinyallerinin erken görünmesi"]
    B --> C["Misillemesiz önleyici ara buluculuk ve izleme"]
    C --> D["Kuruma ve başvuru kanalına güvenin artması"]
    D --> E["Keyfi davranış maliyetinin yükselmesi"]
    E --> F["Sistematik baskı eğiliminin düşmesi"]
```

### B2: Açık Rubrik ve Eş-Danışmanlık Döngüsü

```mermaid
flowchart LR
    A["Önceden yayımlanan rubrik ve eş-danışmanlık"] --> B["Tekil karar verici bağımlılığının azalması"]
    B --> C["Değerlendirme gerekçelerinin izlenebilir olması"]
    C --> D["Yapıcı itirazın normalleşmesi"]
    D --> E["Gerekçesiz ve keyfi kararların erken elenmesi"]
```

## Kaldıraç Noktaları Özeti

| Döngü | Kırılma / Kaldıraç Noktası | Neden Etkili? | İlgili Doküman |
| :--- | :--- | :--- | :--- |
| **R1 (Suskunluk)** | Tekil ihbar baskısını azaltıp birim bazlı anonim ölçüm kurmak | Kişisel hedef olma riskini düşürerek erken sinyal üretir | [Kampüs İklim Anketi](../../araclar-ve-sablonlar/kampus-iklim-anketi.md) |
| **R1 (Cezasızlık)** | Denetleyen merciyi bölüm/fakülte hiyerarşisinden ayırmak | Çıkar çatışmasını ve "sonuç alınamaz" algısını kırar | [Ombudsmanlık Modeli](../../cozum-tasarimlari/ombudsmanlik-modeli.md) |
| **R2 (Kuşaklararası)** | Yetki ve geri bildirim sınırlarını yazılı kurallara bağlamak | "Gelenek" söylemini nesnel davranış standardıyla değiştirir | [Topluluk Davranış Kuralları](../../cozum-tasarimlari/topluluk-davranis-kurallari.md) |
| **R3 (Kaynak tekeli)** | Dönemlik bilgi ve süreç rehberlerini herkese açık ve devredilebilir kılmak | Bilgiye erişimi sosyal/hiyerşik onaydan koparır | [Açık Kaynak Arşiv Protokolü](../../cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md) |
| **B2 (Bağımlılık)** | İkinci okuyucu, eş-danışman ve yazılı tez tutanağı | Çıkış maliyetini ve tek elde toplanan takdir gücünü düşürür | [Eş-Danışmanlık Protokolü](../../cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md) |
