# Katkı ve Anonimleştirme Rehberi

`akademik-ayna` deposuna yapılan her katkı; kişi veya kurum hedef göstermeden **sistemin nasıl işlediğini** görünür kılmayı ve **ölçülebilir çözüm önerileri** üretmeyi hedeflemelidir. Katılmadan önce [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) dosyasını da gözden geçirin.

## 1. Kabul Edilmeyen İçerikler

Aşağıdaki öğeleri içeren Issue veya Pull Request (PR) kayıtları incelenmeden kapatılır veya düzenleme istenir:

- Gerçek kişi adları, kullanıcı adları, e-posta adresleri, telefon numaraları, T.C. kimlik numaraları.
- Üniversite/fakülte/bölüm/yıl kombinasyonu üzerinden tekil bir kişiyi doğrudan işaret eden ayrıntılar (ör. tek bir öğretim üyesinin yürüttüğü spesifik bir ders veya laboratuvarın birebir tarifi).
- Ekran görüntüsü, ses/video kaydı, mesaj dökümü, dilekçe taraması veya ham kişisel veri.
- Kanıtlanmamış suçlamalar, hakaret veya toplu karalama ifadeleri.
- Doldurulmuş kişisel olay günlükleri veya devam eden soruşturmalara ait gizli belgeler.

## 2. Anonimleştirme Kontrol Listesi

Yeni bir örüntü, rehber veya şablon önermeden önce şu kontrolleri uygulayın:

- [ ] Kurum ve şehir bilgisi genelleştirildi mi? (Örn. "bir devlet üniversitesinin mühendislik alanında", "bir öğrenci proje topluluğunda")
- [ ] Kişi adı ve tekilleştirici unvan-tarih-ders eşleşmeleri kaldırıldı mı?
- [ ] Olay tekil bir hikâye olarak değil, **tekrarlayan davranış örüntüsü** olarak mı yazıldı?
- [ ] Bu örüntüyü besleyen makro (yapısal) veya mikro (davranışsal) kök neden belirtildi mi?
- [ ] Örüntüye karşılık en az bir önleyici veya düzeltici çözüm önerisi eklendi mi?
- [ ] Örnek e-posta veya iletişim alanlarında yalnızca açık yer tutucular (`ad.soyad@ornek.edu.tr`, `05XX XXX XX XX` vb.) kullanıldı mı?

## 3. Kaynak ve Doğrulama Standartları

- **Mevzuat atıfları:** Kanun numarası, ilgili madde ve değişiklik durumu kontrol edilmeli; mümkünse `mevzuat.gov.tr` veya `resmigazete.gov.tr` gibi birincil resmî kaynak bağlantısı eklenmelidir.
- **Sayısal veriler ve istatistikler:** Sosyal medya anketleri yerine hakemli araştırmalar, lisansüstü tezler veya resmî kurum raporları tercih edilmeli; örneklem, yıl ve tam kaynak künyesi yazılmalıdır. Doğrulanamayan rakam veya karar numarası eklenmemelidir.
- **Dil ve ton:** Yargılayıcı veya ajitatif dil yerine gözleme, örüntüye ve tasarım sorunlarına odaklanan nesnel bir üslup kullanılmalıdır.
- **Dosya ve klasör adları:** Tamamen ASCII küçük harf ve tire (`-`) kullanılmalı; Türkçe karakter ve boşluk kullanılmamalıdır.

## 4. Katkı Akışı

1. Önce mevcut dokümanlarda veya Issue başlıklarında aynı kök nedenin tartışılıp tartışılmadığını kontrol edin.
2. Yeni bir örüntü bildirecekseniz [Anonim Örüntü Bildirimi](./.github/ISSUE_TEMPLATE/oruntu-bildirimi.yml) formunu, yeni bir çözüm protokolü önerecekseniz [Çözüm Önerisi](./.github/ISSUE_TEMPLATE/cozum-onerisi.yml) formunu kullanın.
3. Mevcut bir dosyayı geliştirmek veya yeni bir doküman eklemek için fork oluşturun ve açıklayıcı bir branch açın (ör. `feat/yeni-protokol`, `fix/mevzuat-guncelleme`, `docs/taksonomi-netlestirme`).
4. Değişikliklerinizi commit etmeden önce yerel doğrulama aracını çalıştırın:

   ```bash
   python araclar-ve-sablonlar/dogrulama-araclari/kontroller.py
   ```

5. PR açıklamasında değişikliğin hangi kök nedene, taksonomi koduna veya çözüme dokunduğunu özetleyin ve PR şablonundaki kontrol listesini eksiksiz doldurun.

## 5. Güvenlik ve Gizlilik İhlali Bildirimi

Depodaki herhangi bir içerikte sehven kişisel veri, kimlik açığa çıkarıcı ayrıntı veya gizlilik riski fark ederseniz, ilgili veriyi herkese açık yeni bir Issue içine **kopyalamadan** depo yöneticileriyle doğrudan iletişime geçerek veya yalnızca dosya/satır numarası belirterek kaldırma talebinde bulunun.
