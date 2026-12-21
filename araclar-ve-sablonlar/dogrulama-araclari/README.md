# Doğrulama Araçları

Bu dizin, `akademik-ayna` deposunun gizlilik, adlandırma ve bağlantı bütünlüğünü koruyan sıfır bağımlılıklı teknik kontrol araçlarını içerir.

## `kontroller.py`

Yalnızca Python 3 standart kütüphanesini kullanır (`PyYAML` kuruluysa YAML dosyalarını ayrıca tam olarak ayrıştırır).

### Yapılan Kontroller

1. **Dosya ve klasör adları:** ASCII dışı karakter ve boşluk kontrolü (`.git` hariç).
2. **PII / Gizlilik taraması:** Tüm `.md`, `.yml` ve `.yaml` dosyalarında gerçek e-posta adresi (izinli yer tutucular: `ornek.edu.tr`, `example.com`, `example.org`, `example.net`, `universite.edu.tr`), Türkiye cep telefonu biçimleri ve TCKN sağlama algoritmasını geçen 11 haneli sayı taraması.
3. **Markdown bağlantı ve anchor kontrolü:** Göreli dosya bağlantılarının varlığını ve `#baslik` anchor'larının hedef dosyadaki gerçek başlıklarla (GitHub'ın Türkçe Unicode slug mantığı dahil) eşleştiğini doğrular. Kod blokları (` ``` `) içindeki metinler atlanır.
4. **YAML yapı kontrolü:** `.github/` altındaki Issue şablonları ve workflow dosyalarının boş olmadığını, sekme karakteri (`\t`) içermediğini ve temel anahtarlara sahip olduğunu denetler.

### Çalıştırma

Depo kök dizininden:

```bash
python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py
```

### Çıkış Kodları

- `0`: Tüm kontroller hatasız geçti.
- `1`: En az bir hata bulundu (ayrıntılar standart çıktıda listelenir).

## Lisans

Bu dizindeki kodlar ve betikler [MIT Lisansı](../../LICENSE) altındadır.
