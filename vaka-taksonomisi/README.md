# Vaka Taksonomisi (Anonim Örüntü Sınıflandırması)

![Dört ilişki ekseni izometrik kampüs illüstrasyonu](../gorseller/dort-iliski-ekseni.jpg)

Bu dizin, gerçek kişi veya kurum adı vermeden Türkiye'deki yükseköğretim ortamlarında tekrarlayan psikolojik taciz ve güç kötüye kullanımı **örüntülerini** sistematik biçimde sınıflandırır.

## Kodlama Sistemi

Her örüntü, ilişki eksenini ve sıra numarasını gösteren benzersiz bir kod taşır:

| Önek | İlişki Ekseni | Örüntü Sayısı | Dosya |
| :--- | :--- | :---: | :--- |
| `OA` | Akademisyen → Öğrenci (Lisans ve Lisansüstü) | 8 (`OA-01`–`OA-08`) | [ogrenci-akademisyen.md](./ogrenci-akademisyen.md) |
| `AA` | Akademisyen ↔ Akademisyen (Dikey ve Yatay) | 8 (`AA-01`–`AA-08`) | [akademisyen-akademisyen.md](./akademisyen-akademisyen.md) |
| `AD` | Öğrenci ↔ Öğrenci ve Dijital Ortamlar | 7 (`AD-01`–`AD-07`) | [akran-ve-dijital-zorbalik.md](./akran-ve-dijital-zorbalik.md) |
| `ID` | İdari Süreçler ve Kurumsal Yapı | 7 (`ID-01`–`ID-07`) | [idari-surecler.md](./idari-surecler.md) |

*(v1.1 güncellemesi: Saha istihbaratı ve açık şikâyet kümeleri ışığında 22 örüntü kodu **30 örüntü koduna** genişletildi; bkz. [saha-istihbarati/README.md](../saha-istihbarati/README.md) ve [oruntu_frekans_ve_risk_haritasi.csv](../veri-setleri/oruntu_frekans_ve_risk_haritasi.csv).)*

## Münferit Çatışma ile Sistematik Örüntü Ayrımı

Bir örüntünün taksonomi kapsamında mobbing riski olarak değerlendirilebilmesi için genellikle şu üç göstergeden birden fazlası gözlenir:

1. **Süreklilik / Tekrar:** Davranışın tekil bir anlık gerilim değil, haftalara/aylara veya farklı teslim/karar döngülerine yayılması.
2. **Güç Asimetrisi:** Taraflar arasında not, tez, kadro, burs, kıdem veya grup baskısı kaynaklı belirgin bir denge farkı bulunması.
3. **Yıpratıcı veya Dışlayıcı Etki:** Davranışın hedef kişinin akademik/mesleki üretimini engellemesi, ortamdan uzaklaştırması veya itiraz kapasitesini düşürmesi.

## Standart Örüntü Kartı Yapısı

Her örüntü kartı beş sabit alandan oluşur:
- **Tanım** (kişi/kurum bağımsız yapısal özet)
- **Gözlemlenebilir Sinyaller** (somut ve yorumsuz işaretler)
- **Besleyen Kök Nedenler** (makro/mikro bağlantısı)
- **Yapısal Çözüm Bağlantısı** (ilgili protokol/araç linki)
- **Bireysel Kayıt / Korunma Notu** (hukuka uygun iz bırakma adımı)

Yeni bir örüntü önermek için [Anonim Örüntü Bildirimi](../.github/ISSUE_TEMPLATE/oruntu-bildirimi.yml) formunu kullanabilirsiniz.
