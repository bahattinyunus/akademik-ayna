# Güvenlik ve Gizlilik Bildirim Politikası (Security Policy)

`akademik-ayna`, Türkiye'deki yükseköğretim kurumlarında mobbingin kök nedenlerini ve kurumsal çözüm mekanizmalarını belgeleyen açık kaynaklı bir bilgi deposudur. Bu depoda **kişisel veri barındırılmaması** ve **anonimlik ilkesinin korunması**, teknik güvenlik açıkları kadar kritik kabul edilir.

## Desteklenen Sürümler

Aşağıdaki tablo, aktif olarak güvenlik ve gizlilik düzeltmesi alan sürüm hatlarını gösterir (bkz. [CHANGELOG.md](./CHANGELOG.md)):

| Sürüm | Destek Durumu | Açıklama |
| --- | --- | --- |
| `3.x` | Destekleniyor | Güncel sürüm hattı; tüm gizlilik, veri ve araç düzeltmeleri öncelikli uygulanır. |
| `2.x` | Destekleniyor (güvenlik/KVKK) | Kritik KVKK/PII ihlali ve araç güvenlik düzeltmeleri geriye dönük değerlendirilir. |
| `1.x` | Desteklenmiyor | Eski sürüm hattı; güncel düzeltmeler için `3.x` sürümüne geçilmesi önerilir. |

## Bildirim Kapsamı

Aşağıdaki durumları bu politika kapsamında **özel kanaldan** bildirebilirsiniz:

- **KVKK ve kişisel veri (PII) riskleri:** Depo dosyalarında, commit geçmişinde, eklerde veya açıklamalarda sehven yer alan gerçek kişi adı, e-posta adresi, telefon numarası, T.C. kimlik numarası, kurum/bölüm/ders/tarih kombinasyonu ile tekil bir kişiyi işaret eden bilgiler.
- **Gizli/özel belge sızıntısı:** Ekran görüntüsü, mesaj dökümü, dilekçe taraması, ses veya görüntü kaydı gibi paylaşılmaması gereken materyaller.
- **Araç ve otomasyon güvenlik açıkları:** `araclar-ve-sablonlar/` altındaki Python/HTML araçlarında veya `.github/workflows/` iş akışlarında tespit edilen güvenlik zafiyetleri (ör. çevrimdışı olması gereken HTML aracında beklenmeyen dış kaynak çağrısı, enjeksiyon riski, hatalı izin kapsamı).

## Sorumlu Bildirim Süreci (KVKK / PII)

1. **Veriyi herkese açık alana kopyalamayın:** Kişisel veriyi veya hassas bilgiyi yeni bir Issue, Pull Request veya yorum içine **kesinlikle yapıştırmayın**.
2. **Özel kanalı kullanın:** Depo sayfasındaki **Security → Advisories → "Report a vulnerability"** (GitHub Security Advisories) bağlantısı üzerinden özel bildirim açın.
3. **Yalnızca konum ve risk özeti verin:** Bildiriminizde mümkünse şu bilgileri paylaşın:
   - Etkilenen **dosya yolu** ve **satır numarası** (veya commit SHA / araç adı),
   - Riskin türü (ör. e-posta sızıntısı, tekilleştirici detay, otomasyon açığı),
   - Varsa önerilen düzeltme veya anonimleştirme yaklaşımı.
4. **Herkese açık referans gerekiyorsa:** Yalnızca dosya ve satır numarasını anmak zorunda kaldığınız durumlarda hassas içeriğin kendisini alıntılamayın; önce özel kanaldan bildirim yapın.

> **Önemli:** Git geçmişine girmiş kişisel verilerin yalnızca yeni bir commit ile silinmesi yeterli olmayabilir. Bu nedenle dosya kaldırma ve gerekirse geçmiş temizliği depo bakıcıları tarafından değerlendirilir.

## Hedef Yanıt Süresi

Gönüllü açık kaynak bakım modeli çerçevesinde hedef sürelerimiz aşağıdadır:

| Aşama | Hedef Süre |
| --- | --- |
| İlk alındı bildirimi | 48 saat içinde |
| KVKK / PII riskinin ilk doğrulaması ve geçici kaldırma değerlendirmesi | 72 saat içinde |
| Düzeltme, anonimleştirme veya güvenlik güncellemesinin uygulanması | Kritiklik düzeyine göre 7 gün içinde |

## English Summary

`akademik-ayna` treats accidental exposure of personal data (KVKK / PII) with the same priority as software security vulnerabilities.

- **Supported versions:** `3.x` (actively supported), `2.x` (critical privacy/security fixes only), `1.x` (unsupported).
- **What to report:** Real names, contact info, national ID numbers, identifying institution/department/date combinations, leaked private documents/media, or security issues in scripts/workflows (`araclar-ve-sablonlar/`, `.github/workflows/`).
- **How to report:** Do **not** paste sensitive data into a public Issue or Pull Request. Use GitHub Security Advisories (**Security → Advisories → "Report a vulnerability"**) and reference only the affected **file path**, **line number** (or commit SHA), and risk type.
- **Target response times:** Acknowledgement within 48 hours; initial privacy triage within 72 hours; remediation target within 7 days depending on severity.
