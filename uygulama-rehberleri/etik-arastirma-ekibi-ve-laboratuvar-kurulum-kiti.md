# Etik Araştırma Ekibi ve Laboratuvar Kurulum Kiti

![Protokol ve CRediT stüdyosu illüstrasyonu](../gorseller/protokol-ve-credit-studyosu.svg)

> **Hedef Kitle:** Laboratuvar yürütücüleri (PI), proje koordinatörleri, araştırma grubu liderleri, yüksek lisans/doktora öğrencileri ve proje bursiyerleri.
> **Süre:** **1. Gün / Dönem Başı Kurulumu** (yaklaşık 2–3 saatlik ortak oturum).
> **Not:** Bu kit önleyici iyi uygulama paketidir; yürürlükteki üniversite yönetmelikleri, etik kurul kararları ve fon sözleşmeleri (TÜBİTAK/BAP/Horizon Europe) saklıdır.

> **"Yazarlık için dört koşulun tamamı birlikte karşılanmalıdır; tek başına fon sağlama veya laboratuvar kaynağı sunma yazarlık hakkı doğurmaz."**
> — *ICMJE & CRediT (ANSI/NISO Z39.104-2022, 14 standart rol)*

> **"Güvenli ve destekleyici araştırma ortamı, düzenli geri bildirim ve sürdürülemez ilişki hâlinde yapılandırılmış danışman/lab değişikliği üçlü taahhüt yapısının (mentor–mentee–kurum) parçasıdır."**
> — *AAMC Compact Between Biomedical Graduate Students and Their Research Advisors (2008; 2016–2017 güncellemesi)*

İlgili araçlar: [Protokol Stüdyosu (`docs/protokol-studyosu.html`)](../docs/protokol-studyosu.html) · [`protokol_uretici.py`](../araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py) · [CRediT/ICMJE Protokolü](../araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md) · [Danışman–Öğrenci Mutabakatı](../araclar-ve-sablonlar/danisman-ogrenci-mutabakat-metni.md) · [Staj ve Laboratuvar Güvenli Çalışma Protokolü](../cozum-tasarimlari/staj-ve-laboratuvar-guvenli-calisma-protokolu.md)

---

## 1. Neden "1. Gün Uyum Paketi"?

Araştırma ekiplerindeki en ağır çatışmaların (`OA-02`, `OA-03`, `OA-05`, `OA-06`, `AA-03`) büyük bölümü proje sonunda değil, **proje başında yazılılaştırılmamış beklentilerin** belirsizliğinden doğar. İlk gün kurulumu, kişisel güvene değil **şeffaf ve denetlenebilir kurallara** dayalı bir çalışma kültürü kurar.

---

## 2. Beş Zorunlu Kurulum Bileşeni

| # | Bileşen | Somut Çıktı | Doğrulama / Araç |
| :---: | :--- | :--- | :--- |
| **1** | **CRediT (14 Rol) + ICMJE 4/4 Başlangıç Matrisi** | Her katılımcının planlanan `L`/`E`/`S` rolleri ve yeniden müzakere tarihleri | `protokol_uretici.py --type credit` / [Protokol Stüdyosu](../docs/protokol-studyosu.html) |
| **2** | **Danışman–Öğrenci Çalışma Mutabakatı** | Görüşme sıklığı, yazılı tutanak (≤ 2 iş günü), taslak SLA (10–15 iş günü) ve eş-danışman | `protokol_uretici.py --type mutabakat` |
| **3** | **Ortak Veri & Sürüm Kontrol Sözleşmesi** | Ham veri/kod erişim yetkisinin yürütücü tekeli dışında kurumsal depoda (Git/OSF) korunması | Erişim kesme yasağı ve yedekleme logu |
| **4** | **Bağlantıyı Kesme & İş Yükü Sınırı** | Mesai dışı/hafta sonu acil olmayan yanıt yasağı; haftalık saat ve yıllık izin planı | [Rapor #14](../arastirmalar/uzaktan-egitim-yapay-zeka-ve-dijital-gozetim-mobbingi.md) |
| **5** | **İkili Başvuru & Misillemesiz Çıkış Kanalı** | Ekip içi sorunda yürütücü dışındaki bağımsız temas noktası ve rotasyon hakkı | [Kart 07](../hizli-basvuru-kartlari/kart-07-bursiyer-ve-kismi-zamanli.md) / [Kart 14](../hizli-basvuru-kartlari/kart-14-misilleme-karsiti-acil-koruma-karti.md) |

---

## 3. Adım Adım Kurulum Kontrol Listesi (90 Dakikalık Açılış Toplantısı)

1. **0–15 dk — Ortak Amaç ve Sınırlar:** Çalışma saatleri, izin dönemleri, toplantı tutanağı kuralı ve kapsam dışı kişisel iş yasağı okunur.
2. **15–40 dk — CRediT & Veri Erişimi:** Proje çıktıları listelenir; [Protokol Stüdyosu](../docs/protokol-studyosu.html) üzerinde başlangıç matrisi oluşturulur, JSON olarak ekip deposuna kaydedilir ve `protokol_uretici.py --type credit --check-ethics` ile etik ön kontrol yapılır.
3. **40–65 dk — Mutabakat & Eş-Danışmanlık:** Lisansüstü öğrencilerle SLA süreleri ve 4 dönemlik kilometre taşları yazılılaştırılır.
4. **65–80 dk — Güvenli Kanal ve Kriz Prosedürü:** Anlaşmazlık durumunda önce yazılı netleştirme, ardından bölüm dışı ikinci okuyucu/ombudsman kanalı duyurulur.
5. **80–90 dk — Yeniden Gözden Geçirme Takvimi:** Dönem ortası nabız (`k >= 10` ise anonim anket), gönderim öncesi CRediT güncellemesi ve yıllık yenileme tarihleri sabitlenir.

---

## 4. Dönem İçi ve Dönem Sonu Etik Denetim

- Gönderim öncesi her makalede `python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/protokol_uretici.py --type credit --json-input credit-matrisi.json --check-ethics` komutu çalıştırılır; **hediye** veya **hayalet yazarlık** uyarısı varsa gönderim öncesi düzeltilir.
- Ekip üyeleri ayrıldığında veya proje bittiğinde **orijinal katkı kayıtları** (Git commit, laboratuvar defteri, analiz scripti) erişime kapatılamaz.
- Yıllık olarak [Kurumsal Olgunluk & Kıyas Aracı](../docs/kurum-kiyas.html) ile ekibin bağlı olduğu birimin şeffaflık ve koruma puanı gözden geçirilir.
