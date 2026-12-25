/* Otomatik uretilmis dosya - elle duzenlemeyin.
 * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py
 */
window.AKADEMIK_AYNA_SABLONLAR = {
  "dilekceler": [
    {
      "body": "T.C.\n{universite_adi}\n{birim_adi}'na\n\nKonu: Sınav / Değerlendirme Sonucunun Gerekçeli İncelenmesi Talebi\n\n{tarih}\n\n{program_adi} programı {sinif} sınıf {ogrenci_no} numaralı öğrencisiyim.\n{donem} döneminde aldığım {ders} dersinin {degerlendirme_turu} değerlendirmesine\nilişkin ilan edilen notum {ilan_notu} olarak görünmektedir.\n\nİlgili değerlendirmeye ait cevap kâğıdımın / çalışmamın maddi hata yönünden ve\nilan edilmiş değerlendirme ölçütleri (rubrik) çerçevesinde yeniden incelenmesini,\nsonucun tarafıma yazılı ve gerekçeli olarak bildirilmesini arz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci No: {ogrenci_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ekler}",
      "deadline_note": "İlan tarihinden itibaren yönetmelikteki itiraz süresini kontrol edin (çoğu kurumda 3–7 iş günü).",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Fakülte / Yüksekokul / Bölüm Başkanlığı",
          "sample": "[Fakülte / Yüksekokul / Bölüm Başkanlığı]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "program_adi",
          "label": "Bölüm / Program Adı",
          "sample": "[Bölüm / Program Adı]"
        },
        {
          "hint": "",
          "key": "sinif",
          "label": "Sınıf",
          "sample": "[Sınıf]"
        },
        {
          "hint": "",
          "key": "ogrenci_no",
          "label": "Öğrenci No",
          "sample": "[Öğrenci No]"
        },
        {
          "hint": "",
          "key": "donem",
          "label": "Akademik Yıl / Dönem",
          "sample": "[Akademik Yıl / Dönem]"
        },
        {
          "hint": "",
          "key": "ders",
          "label": "Ders Kodu ve Adı",
          "sample": "[Ders Kodu - Ders Adı]"
        },
        {
          "hint": "",
          "key": "degerlendirme_turu",
          "label": "Değerlendirme Türü",
          "sample": "[Vize / Final / Proje / Sözlü]"
        },
        {
          "hint": "",
          "key": "ilan_notu",
          "label": "İlan Edilen Not",
          "sample": "[Not]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ekler",
          "label": "Ekler",
          "sample": "[Varsa teslim/yükleme zaman damgası veya ilan edilen rubrik kopyası]"
        }
      ],
      "id": 1,
      "legislation": "İlgili Üniversite Eğitim-Öğretim ve Sınav Yönetmeliği",
      "specific_note": "Maddi hata incelemesi ile akademik takdir itirazı ayrımını gözetin; rubrik veya teslim zaman damgası ekleyin.",
      "title": "Sınav / Değerlendirme Gerekçesi ve Yeniden İnceleme"
    },
    {
      "body": "T.C.\n{universite_adi}\n{enstitu_adi} Müdürlüğü'ne\n\nKonu: Tez Danışmanı Değişikliği Talebi\n\n{tarih}\n\nEnstitünüz {program_adi} {program_duzeyi} programı {ogrenci_no} numaralı\nöğrencisiyim. {donem} itibarıyla mevcut danışmanım {mevcut_danisman} ile tez\nsürecimi sürdürmekteyim.\n\n{gerekce} nedeniyle tez çalışmamı sağlıklı ve zamanında sürdürebilmek amacıyla\ndanışman değişikliği yapılmasına ihtiyaç doğmuştur.\n\nÜniversitemiz Lisansüstü Eğitim ve Öğretim Yönetmeliği'nin ilgili hükümleri\nçerçevesinde danışman değişikliği talebimin değerlendirilmesini, mevcut tez\naşamasında ürettiğim özgün çalışmaların ve akademik haklarımın gözetilmesini\nve sonucun tarafıma yazılı olarak bildirilmesini arz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci No: {ogrenci_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "Azami öğrenim ve tez önerisi/savunma takvimini etkilemeden önce başvuru yapın.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "enstitu_adi",
          "label": "Enstitü Adı",
          "sample": "[Enstitü Adı]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "program_adi",
          "label": "Anabilim Dalı / Program Adı",
          "sample": "[Anabilim Dalı / Program Adı]"
        },
        {
          "hint": "",
          "key": "program_duzeyi",
          "label": "Program Düzeyi",
          "sample": "[Tezli Yüksek Lisans / Doktora]"
        },
        {
          "hint": "",
          "key": "ogrenci_no",
          "label": "Öğrenci No",
          "sample": "[Öğrenci No]"
        },
        {
          "hint": "",
          "key": "donem",
          "label": "Başlangıç Dönemi",
          "sample": "[Dönem]"
        },
        {
          "hint": "",
          "key": "mevcut_danisman",
          "label": "Mevcut Danışman (Unvan / Rol)",
          "sample": "[Unvan / Rol]"
        },
        {
          "hint": "",
          "key": "gerekce",
          "label": "Değişiklik Gerekçesi",
          "sample": "[Akademik çalışma yönelimi değişikliği / araştırma sürecindeki uyum sorunu]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Varsa önerilen yeni danışman kabul formu / güncel tez ilerleme özeti]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Varsa önceki danışmanla yapılmış tarihli yazışma özetleri]"
        }
      ],
      "id": 2,
      "legislation": "Üniversite Lisansüstü Eğitim ve Öğretim Yönetmeliği",
      "specific_note": "Üretilen özgün veri, kod ve tez taslaklarının korunması ile akademik hakların devri konusunu yazılılaştırın.",
      "title": "Lisansüstü Danışman Değişikliği"
    },
    {
      "body": "T.C.\n{universite_adi}\n{yetkili_birim}'a\n\nKonu: Tekrarlayan Olumsuz Tutum ve Uygulamalara İlişkin İdari İnceleme Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu} olarak görev yapmaktayım / öğrenim\ngörmekteyim.\n\n{baslangic_tarihi} tarihinden bu yana süregelen ve aşağıda kronolojik olarak\nözetlenen somut olaylar, eğitim/çalışma sürecimi olumsuz etkilemekte ve\nsistematik bir yıldırma örüntüsü oluşturmaktadır:\n\n1. {olay_1}\n2. {olay_2}\n3. {olay_3}\n\n6 Mart 2025 tarihli 2025/3 sayılı Cumhurbaşkanlığı Genelgesi, {statu_mevzuat}\nve ilgili mevzuat çerçevesinde; gizlilik ve kişisel verilerin korunması ilkeleri\ngözetilerek gerekli idari incelemenin başlatılmasını, süreç boyunca olası\nmisillemelere karşı koruyucu tedbirlerin değerlendirilmesini ve sonucun tarafıma\nyazılı olarak bildirilmesini arz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. Kronolojik olay özeti\n2. {ek_2}",
      "deadline_note": "İdari başvuru yanıt süresi kural olarak 30 gündür; dış kanallara (KDK/TİHEK) geçişte bu tarih ve EBYS no esastır.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "yetkili_birim",
          "label": "Muhatap Birim",
          "sample": "[Rektörlük / Psikolojik Tacizle Mücadele Birimi / Etik Kurul]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Görev / Öğrenim Birimi",
          "sample": "[Birim / Fakülte / Bölüm Adı]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"
        },
        {
          "hint": "",
          "key": "baslangic_tarihi",
          "label": "Başlangıç Tarihi",
          "sample": "[Başlangıç Tarihi]"
        },
        {
          "hint": "",
          "key": "olay_1",
          "label": "Olay 1 (Tarih - Yer/Kanal - Somut Olay)",
          "sample": "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"
        },
        {
          "hint": "",
          "key": "olay_2",
          "label": "Olay 2 (Tarih - Yer/Kanal - Somut Olay)",
          "sample": "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"
        },
        {
          "hint": "",
          "key": "olay_3",
          "label": "Olay 3 (Tarih - Yer/Kanal - Somut Olay)",
          "sample": "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"
        },
        {
          "hint": "",
          "key": "statu_mevzuat",
          "label": "Statüye Göre İlgili Kanun",
          "sample": "[2547 / 657 / 4857 ve TBK m. 417]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Varsa resmi e-posta çıktıları, önceki başvuru kayıt numaraları]"
        }
      ],
      "id": 3,
      "legislation": "2025/3 s. Cumhurbaşkanlığı Genelgesi, 2547 / 657 / 4857 ve TBK m. 417",
      "specific_note": "Yorum ve sıfatlar yerine tarih, yer, kanal, somut işlem ve belge referansı içeren kronolojik örüntü sunun.",
      "title": "Kurum İçi Mobbing İnceleme Başvurusu"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'ne\n\nKonu: 4982 Sayılı Bilgi Edinme Hakkı Kanunu Kapsamında Başvuru Akıbeti Talebi\n\n{tarih}\n\n{onceki_tarih} tarihinde {onceki_birim}'e sunduğum {ebys_no} sayılı dilekçem ile\n{talep_konusu} hakkında başvuruda bulundum. Ancak aradan geçen süre zarfında\ntarafıma yazılı bir yanıt ulaşmamıştır.\n\n4982 sayılı Bilgi Edinme Hakkı Kanunu kapsamında;\n1. Söz konusu başvurunun hangi birimde ve hangi aşamada olduğunun,\n2. Başvuru hakkında herhangi bir karar veya işlem tesis edilip edilmediğinin,\n3. Edildi ise karar tarih ve sayısının\n\nyasal süresi içinde tarafıma yazılı olarak bildirilmesini arz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}",
      "deadline_note": "İdare başvuruyu 15 iş günü içinde (başka kurum/birim bilgisi gerektirirse 30 iş günü) yanıtlamakla yükümlüdür.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Rektörlük / Bilgi Edinme Birimi]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "onceki_tarih",
          "label": "Önceki Başvuru Tarihi",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "onceki_birim",
          "label": "Önceki Başvuru Birimi",
          "sample": "[İlgili Birim]"
        },
        {
          "hint": "",
          "key": "ebys_no",
          "label": "Önceki Evrak Kayıt / EBYS Sayı No",
          "sample": "[Evrak Kayıt / EBYS Sayı No]"
        },
        {
          "hint": "",
          "key": "talep_konusu",
          "label": "Önceki Talep Konusu",
          "sample": "[kısa talep konusu]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Evrak kayıt numaralı önceki dilekçe kopyası]"
        }
      ],
      "id": 4,
      "legislation": "4982 Sayılı Bilgi Edinme Hakkı Kanunu",
      "specific_note": "Önceki dilekçenin tarih ve EBYS kayıt numarasını mutlaka belirtin; ret hâlinde BEDK itiraz süresi 15 gündür.",
      "title": "4982 Bilgi Edinme ve Evrak Akıbeti Sorgulama"
    },
    {
      "body": "T.C.\nKAMU DENETÇİLİĞİ KURUMU BAŞKANLIĞI'NA\n(e-Başvuru: ombudsman.gov.tr veya fiziki teslim)\n\nŞikâyetçi Bilgileri:\nAd Soyad: {ad_soyad}\nT.C. Kimlik No: {tckn}\nStatü / Görev: {statu}\nİletişim E-posta: {eposta}\nİletişim / Tebligat Adresi: {tebligat_adresi}\n\nŞikâyet Edilen İdare: {idare_adi}\nKonu: {konu} hakkında inceleme ve tavsiye kararı verilmesi talebi.\n\nBaşvuru Özeti ve Kronoloji:\n1. {kronoloji_1}\n2. {kronoloji_2}\n3. {kronoloji_3}\n4. {kronoloji_4}\n\nİyi Yönetim İlkeleri ve Hukuki Değerlendirme:\nYukarıda özetlenen süreçte {ihlaledilen_ilkeler} ilkelerine aykırı hareket\nedildiği değerlendirilmektedir. İlgili uyuşmazlık hâlen herhangi bir yargı\nmerciinde derdest değildir. *(Telafisi güç/imkânsız zarar nedeniyle doğrudan\nbaşvuruluyorsa bu gerekçe ayrıca açıkça yazılmalıdır.)*\n\nTalep (Net ve Ölçülebilir):\n6328 sayılı Kamu Denetçiliği Kurumu Kanunu kapsamında başvurumun incelenerek;\n1. {somut_talep},\n2. İlgili idareye bu yönde TAVSİYE KARARI verilmesi\n\nhususunda gereğini arz ederim.\n\nTarih: {tarih}\nAd Soyad: {ad_soyad}\nİmza:\n\nEkler:\n1. Kronolojik olay ve yazışma özeti\n2. Kurum içi başvuru dilekçesi ve EBYS kayıt numarası kopyası\n3. Kurumun yazılı yanıtı (varsa) ve tebliğ tarihini gösterir belge\n4. {ek_4}",
      "deadline_note": "Kurum içi başvuru (veya zımni ret) sonrası 6 ay içinde başvurun; derdest yargı uyuşmazlığı incelenmez (m. 17/3).",
      "fields": [
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "tckn",
          "label": "T.C. Kimlik No",
          "sample": "[Yalnızca resmî başvuru sırasında doldurulur]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü / Görev",
          "sample": "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "İletişim E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "tebligat_adresi",
          "label": "Tebligat Adresi",
          "sample": "[Açık Tebligat Adresi]"
        },
        {
          "hint": "",
          "key": "idare_adi",
          "label": "Şikâyet Edilen İdare",
          "sample": "[Devlet Üniversitesi Adı / Rektörlüğü]"
        },
        {
          "hint": "",
          "key": "konu",
          "label": "Başvuru Konusu",
          "sample": "[İşlem / eylem / idari ihmal / yetersiz ön inceleme]"
        },
        {
          "hint": "",
          "key": "kronoloji_1",
          "label": "Kronoloji 1",
          "sample": "[GG.AA.YYYY]: [Olayın/işlemin yorumsuz özeti ve ilgili belge/EBYS referansı]"
        },
        {
          "hint": "",
          "key": "kronoloji_2",
          "label": "Kronoloji 2",
          "sample": "[GG.AA.YYYY]: [Tekrarlayan olumsuz tutum veya idari ihmal — somut dayanak]"
        },
        {
          "hint": "",
          "key": "kronoloji_3",
          "label": "Kronoloji 3",
          "sample": "[GG.AA.YYYY]: [Kuruma yapılan yazılı başvurunun tarih ve EBYS sayı numarası]"
        },
        {
          "hint": "",
          "key": "kronoloji_4",
          "label": "Kronoloji 4",
          "sample": "[GG.AA.YYYY]: [Kurumun verdiği ret/eksik cevap tarihi veya zımni ret tarihi]"
        },
        {
          "hint": "",
          "key": "ihlaledilen_ilkeler",
          "label": "İhlal Edilen İyi Yönetim İlkeleri",
          "sample": "[şeffaflık / tarafsızlık / hesap verilebilirlik / makul sürede karar verme]"
        },
        {
          "hint": "",
          "key": "somut_talep",
          "label": "Somut Talep",
          "sample": "[Şikâyet dosyasının tarafsız yeniden değerlendirilmesi / usul hatasının düzeltilmesi]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "ek_4",
          "label": "Ek 4",
          "sample": "[Varsa ilgili kurul kararları, resmî e-postalar, görev/takvim belgeleri]"
        }
      ],
      "id": 5,
      "legislation": "6328 Sayılı Kamu Denetçiliği Kurumu Kanunu",
      "specific_note": "Yalnızca kamu idaresi niteliğindeki devlet üniversitelerini kapsar; vakıf üniversiteleri kapsam dışıdır.",
      "title": "KDK Başvurusu (6328 Sayılı Kanun)"
    },
    {
      "body": "T.C.\nTÜRKİYE İNSAN HAKLARI VE EŞİTLİK KURUMU BAŞKANLIĞI'NA\n(e-Başvuru / KEP: tihek.gov.tr veya fiziki teslim)\n\nBaşvuran Bilgileri:\nAd Soyad: {ad_soyad}\nT.C. Kimlik No: {tckn}\nKurumdaki Statü: {statu}\nİletişim E-posta: {eposta}\nTebligat Adresi: {tebligat_adresi}\n\nMuhatap Kurum / Kişi: {muhatap}\nİlişkilendirilen Ayrımcılık Temeli (6701 m. 3): {ayrimcilik_temeli}\nBaşvuru Türü: {basvuru_turu}\n\n1. Muhataba Ön Başvuru Bilgisi (6701 m. 17/2):\n- Ön başvuru tarihi ve EBYS/kayıt no: {on_basvuru_kaydi}\n- 30 günlük süre sonu / verilen cevap: {on_basvuru_sonuc}\n  *(Telafisi güç zarar istisnasına dayanılıyorsa somut gerekçesi yazılmalıdır.)*\n\n2. Olayların Kronolojisi ve İlliyet Bağı (Kuvvetli Emare / Karine):\nAşağıdaki tekrarlayan eylemlerin yukarıda belirtilen ayrımcılık temeliyle\nbağlantılı olduğunu ve kişiyi dışlama / soğutma / bıktırma etkisi doğurduğunu\ngösteren somut olgular:\n1. {emare_1}\n2. {emare_2}\n3. {emare_3}\n\n3. Talep:\n6701 sayılı Kanun'un 2, 3, 17, 21 ve 25. maddeleri kapsamında;\n1. Sunulan kuvvetli emareler ışığında ispat yükünün muhataba geçirilerek\n   ayrımcılık yasağı ve işyerinde yıldırma iddiamın incelenmesini,\n2. İhlalin tespiti hâlinde gerekli idari yaptırımın uygulanmasını ve ayrımcı\n   uygulamaların sonlandırılması yönünde karar verilmesini\n\narz ederim.\n\nTarih: {tarih}\nAd Soyad: {ad_soyad}\nİmza:\n\nEkler:\n1. Muhataba yapılan ön başvuru dilekçesi, kayıt numarası ve varsa cevabı\n2. Kronolojik olay çizelgesi\n3. {ek_3}",
      "deadline_note": "Muhataba ön başvuru sonrası 30 gün beklenmelidir (telafisi güç zarar hariç); normal e-posta/faks başvurularında asıl dilekçe 15 gün içinde ulaştırılır.",
      "fields": [
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "tckn",
          "label": "T.C. Kimlik No",
          "sample": "[Yalnızca resmî başvuru sırasında doldurulur]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Kurumdaki Statü",
          "sample": "[Akademik / İdari Personel / Araştırma Görevlisi / Öğrenci / Bursiyer]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "İletişim E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "tebligat_adresi",
          "label": "Tebligat Adresi",
          "sample": "[Açık Tebligat Adresi]"
        },
        {
          "hint": "",
          "key": "muhatap",
          "label": "Muhatap Kurum / Kişi",
          "sample": "[Devlet veya Vakıf Üniversitesi Adı / İlgili Birim]"
        },
        {
          "hint": "",
          "key": "ayrimcilik_temeli",
          "label": "Ayrımcılık Temeli (6701 m. 3)",
          "sample": "[cinsiyet / sağlık durumu / engellilik / felsefi ve siyasi görüş / yaş vb.]"
        },
        {
          "hint": "",
          "key": "basvuru_turu",
          "label": "Başvuru Türü",
          "sample": "[İşyerinde yıldırma / doğrudan ayrımcılık / makul düzenleme yapmama]"
        },
        {
          "hint": "",
          "key": "on_basvuru_kaydi",
          "label": "Ön Başvuru Tarihi ve EBYS No",
          "sample": "[GG.AA.YYYY / Sayı No]"
        },
        {
          "hint": "",
          "key": "on_basvuru_sonuc",
          "label": "30 Günlük Süre Sonu / Verilen Cevap",
          "sample": "[Tarih ve ret/cevapsızlık özeti]"
        },
        {
          "hint": "",
          "key": "emare_1",
          "label": "Emare 1",
          "sample": "[GG.AA.YYYY — Yer/Kanal]: [Somut işlem/olay ve emsal kişilere kıyasla farklı muamele]"
        },
        {
          "hint": "",
          "key": "emare_2",
          "label": "Emare 2",
          "sample": "[GG.AA.YYYY — Yer/Kanal]: [Nesnel belgeye/rapora rağmen sürdürülen uygulama]"
        },
        {
          "hint": "",
          "key": "emare_3",
          "label": "Emare 3",
          "sample": "[GG.AA.YYYY — Yer/Kanal]: [Sürekliliği gösteren diğer tarihli belge/yazışma]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "ek_3",
          "label": "Ek 3",
          "sample": "[Kuvvetli emare belgeleri: görevlendirme yazıları, emsal kıyas verisi, raporlar]"
        }
      ],
      "id": 6,
      "legislation": "6701 Sayılı TİHEK Kanunu (m. 2, 3, 17, 21 ve 25)",
      "specific_note": "Devlet ve vakıf üniversitelerini kapsar. 6701 m. 3'teki 15 ayrımcılık temelinden en az biriyle somut illiyet bağı kurulmalıdır.",
      "title": "TİHEK Ayrımcılık Temelli Yıldırma Başvurusu (6701 Sayılı Kanun)"
    },
    {
      "body": "T.C.\n{universite_adi} Rektörlüğü'ne\n({etik_kurul}'na sunulmak üzere)\n\nKonu: Bilimsel Araştırma ve Yayın Etiği İhlali İddiası (Haksız Yazarlık /\n      Emek Katkısının Çıkarılması veya İzinsiz Kullanım) Hakkında Ön İnceleme Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu} olarak çalışmaktayım / öğrenim\ngörmekteyim.\n\n{calisma_adi} başlıklı çalışmada aşağıda künye ve katkı dökümü sunulan\nbilimsel araştırma ve yayın etiği ihlali şüphesinin değerlendirilmesi amacıyla\nbaşvurmaktayım:\n\n1. İlgili Yayın / Çalışma Künyesi:\n- Başlık: {calisma_adi}\n- Yayın / Gönderim Yeri ve Tarihi: {yayin_yeri}\n- DOI / ISBN / Başvuru No (varsa): {doi_isbn}\n- İddia Türü: {iddia_turu}\n\n2. Somut Katkı ve Zaman Damgalı Kronoloji:\n- {katki_1}\n- {katki_2}\n- {katki_3}\n\n3. Hukuki ve Usuli Talep:\n2547 sayılı Yükseköğretim Kanunu'nun 53/A maddesi ve Yükseköğretim Kurumları\nBilimsel Araştırma ve Yayın Etiği Yönergesi kapsamında;\n1. İddiamın yetkili Bilimsel Araştırma ve Yayın Etiği Kurulu tarafından\n   gizlilik ilkesi gözetilerek ön incelemeye alınmasını,\n2. Çalışmaya ilişkin ham veri, sürüm geçmişi ve katkı kayıtlarının delil olarak\n   korunması için gerekli tedbirlerin gözetilmesini,\n3. İnceleme sonucuna göre gerekli idari ve etik sürecin başlatılarak sonucun\n   tarafıma yazılı olarak bildirilmesini\n\narz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. İlgili çalışma / yayın kopyası ve künye bilgisi\n2. Kronolojik katkı tablosu (tarihli taslak sürümleri / Git veya bulut zaman damgaları / ham veri dizini)\n3. {ek_3}\n4. {ek_4}",
      "deadline_note": "Disiplin zamanaşımı ve yayın düzeltme/geri çekme süreçlerini kaçırmamak için delil toplandığında gecikmeden başvurun.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "etik_kurul",
          "label": "İlgili Etik Kurul",
          "sample": "[İlgili Bilimsel Araştırma ve Yayın Etiği Kurulu]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Fakülte / Enstitü / Bölüm Adı",
          "sample": "[Fakülte / Enstitü / Bölüm Adı]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / Bursiyer]"
        },
        {
          "hint": "",
          "key": "calisma_adi",
          "label": "Çalışma / Proje Adı",
          "sample": "[Proje / Makale / Bildiri / Tez Çalışması Adı]"
        },
        {
          "hint": "",
          "key": "yayin_yeri",
          "label": "Yayın / Gönderim Yeri ve Tarihi",
          "sample": "[Dergi / Konferans / Sistem Adı, GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "doi_isbn",
          "label": "DOI / ISBN / Başvuru No (varsa)",
          "sample": "[Numara]"
        },
        {
          "hint": "",
          "key": "iddia_turu",
          "label": "İddia Türü",
          "sample": "[Yazar adının haksız çıkarılması / katkısı olmayan kişinin eklenmesi / izinsiz kullanım]"
        },
        {
          "hint": "",
          "key": "katki_1",
          "label": "Katkı / Kronoloji 1",
          "sample": "[GG.AA.YYYY]: [Araştırma tasarımı, deney, veri, analiz, kod veya yazım katkısı]"
        },
        {
          "hint": "",
          "key": "katki_2",
          "label": "Katkı / Kronoloji 2",
          "sample": "[GG.AA.YYYY]: [Taslak gönderimi, sürüm/Git kaydı veya hakem süreci e-postası]"
        },
        {
          "hint": "",
          "key": "katki_3",
          "label": "Katkı / Kronoloji 3",
          "sample": "[GG.AA.YYYY]: [Yazar listesinde tespit edilen değişiklik ve netleştirme e-postası]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_3",
          "label": "Ek 3",
          "sample": "[Varsa yazarlık mutabakatına ve katkı paylaşımına dair e-posta çıktıları]"
        },
        {
          "hint": "",
          "key": "ek_4",
          "label": "Ek 4",
          "sample": "[Varsa daha önce kuruma veya dergi editörlüğüne yapılan başvuru kayıtları]"
        }
      ],
      "id": 7,
      "legislation": "2547 Sayılı Kanun m. 53/A ve YÖK Bilimsel Araştırma ve Yayın Etiği Yönergesi",
      "specific_note": "Sürüm geçmişi, ham veri zaman damgaları ve resmî yazışma zinciri belirleyicidir; üçüncü kişi verilerini KVKK yönünden koruyun.",
      "title": "Bilimsel Araştırma ve Yayın Etiği Kurulu (2547 m. 53/A)"
    },
    {
      "body": "[Başvuru Kanalı: {kanal}]\nBaşvuru Konusu: {universite_adi} — {kisa_konu} İnceleme Talebi\n\n1. Başvuran Bilgisi ve Kurum İlişkisi:\n{universite_adi}, {birim_adi} bünyesinde {statu} olarak bulunmaktayım.\nİletişim E-posta: {eposta}\n\n2. Önceki Kurum İçi Başvuru Kaydı (Varsa):\n- Tarih ve Birim: {onceki_tarih_birim}\n- EBYS / Kayıt No: {ebys_no}\n- Durum: {onceki_durum}\n\n3. Olay Özeti (Kronolojik ve Yorumsuz):\n- {olay_1}\n- {olay_2}\n- {olay_3}\n\n4. İlgili Mevzuat / Politika Çerçevesi (Kısa Atıf):\n{mevzuat_atfi}\n\n5. Net ve Ölçülebilir Talep:\n1. Yukarıda belirtilen {kisa_konu} hakkında yetkili birimce denetim ve\n   inceleme yapılmasını,\n2. {somut_talep},\n3. Yapılan işlem ve sonuç hakkında tarafıma yazılı bilgi verilmesini\n\narz ederim.\n\nTarih: {tarih}\nAd Soyad: {ad_soyad}\n\nEklenen Belgeler (varsa, PDF ve kişisel verilerden arındırılmış):\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "Mümkünse önce kurum içi EBYS başvurusu yapın; CİMER/YÖK başvurusu İYUK dava açma süresini tek başına durdurmayabilir.",
      "fields": [
        {
          "hint": "",
          "key": "kanal",
          "label": "Başvuru Kanalı",
          "sample": "[CİMER (cimer.gov.tr) / YÖK (yok.gov.tr)]"
        },
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Devlet / Vakıf] [Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Fakülte / Enstitü / Bölüm",
          "sample": "[Fakülte / Enstitü / Bölüm]"
        },
        {
          "hint": "",
          "key": "kisa_konu",
          "label": "Kısa Konu",
          "sample": "[Yanıtsız Dilekçe / Usulsüz Değerlendirme / Tekrarlayan Olumsuz Uygulama]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Akademik Personel / İdari Personel / Bursiyer]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "İletişim E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "onceki_tarih_birim",
          "label": "Önceki Başvuru Tarih ve Birim",
          "sample": "[GG.AA.YYYY — İlgili Birim / Rektörlük]"
        },
        {
          "hint": "",
          "key": "ebys_no",
          "label": "EBYS / Kayıt No",
          "sample": "[Sayı No]"
        },
        {
          "hint": "",
          "key": "onceki_durum",
          "label": "Önceki Başvuru Durumu",
          "sample": "[Yanıt verilmedi (geçen süre: X gün) / Eksik veya gerekçesiz yanıt verildi]"
        },
        {
          "hint": "",
          "key": "olay_1",
          "label": "Olay 1",
          "sample": "[GG.AA.YYYY]: [Somut işlem veya olay 1 — belge/karar tarihi]"
        },
        {
          "hint": "",
          "key": "olay_2",
          "label": "Olay 2",
          "sample": "[GG.AA.YYYY]: [Somut işlem veya olay 2 — tekrarlayan örüntü]"
        },
        {
          "hint": "",
          "key": "olay_3",
          "label": "Olay 3",
          "sample": "[GG.AA.YYYY]: [Tespit edilen mevzuat/usul aykırılığı]"
        },
        {
          "hint": "",
          "key": "mevzuat_atfi",
          "label": "Kısa Mevzuat Atfı",
          "sample": "[2547 s.K. / 4982 s.K. / 2025/3 s. Cumhurbaşkanlığı Genelgesi / ilgili yönetmelik]"
        },
        {
          "hint": "",
          "key": "somut_talep",
          "label": "Somut İzlem Talebi",
          "sample": "[İlgili EBYS başvurumun yazılı ve gerekçeli yanıtlanması / tarafsız inceleme başlatılması]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[EBYS kayıt numaralı önceki dilekçe]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Kronolojik özet ve ilgili resmî yazışma / duyuru çıktıları]"
        }
      ],
      "id": 8,
      "legislation": "3071 s. Dilekçe Hakkı Kanunu, 4982 s. Kanun, 2547 s. Kanun ve 2025/3 Genelgesi",
      "specific_note": "Metin ilgili üniversiteye iletilebileceğinden gereksiz kişisel yorum ve üçüncü kişi verisi eklemeyin.",
      "title": "CİMER / YÖK Yapılandırılmış İdari Başvuru"
    },
    {
      "body": "T.C.\n{universite_adi}\nRektörlük Makamı'na\n\nKonu: 2547 Sayılı Kanun m. 13/b-4 Kapsamındaki Görevlendirme İşlemine İlişkin\n      Somut Hizmet Gereği Gerekçesi ve Yeniden Değerlendirme Talebi\n\n{tarih}\n\nKurumunuz {kadro_birimi} bünyesinde {unvan_gorev} olarak görev yapmaktayım.\nTarafıma {teblig_tarihi} tarihinde tebliğ edilen {yazi_sayisi} sayılı yazı ile\n2547 sayılı Yükseköğretim Kanunu'nun 13/b-4 maddesi uyarınca\n{gorevlendirilen_birim}'de {gorev_suresi} görevlendirilmeme karar verildiği\nbildirilmiştir.\n\nİlgili görevlendirme yazısında;\n1. Mevcut birimimdeki ders, araştırma, laboratuvar veya idari hizmet ihtiyacı,\n2. Görevlendirildiğim birimde uzmanlık alanıma ve kadro görev tanımıma uygun\n   somut kamu yararı / hizmet gereği,\n3. Görevlendirmenin başlangıç–bitiş süresi ve ölçütleri\n\naçıkça ortaya konulmamıştır. {zamansal_baglanti}\n\nİdare hukukunun kamu yararı, hizmet gerekleri, ölçülülük ve gerekçeli işlem\nilkeleri çerçevesinde; söz konusu görevlendirme işleminin yeniden\ndeğerlendirilerek iptalini/kaldırılmasını, aksi hâlde görevlendirmenin somut\nhizmet gereği ve süresinin tarafıma yazılı olarak bildirilmesini arz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nUnvan / Sicil No: {sicil_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "İdari yargı dava açma süresi tebliğden itibaren kural olarak 60 gündür ve hak düşürücüdür; İYUK m. 11 etkisini hukuk birimiyle teyit edin.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "kadro_birimi",
          "label": "Kadro Birimi / Fakülte / Bölüm",
          "sample": "[Kadro Birimi / Fakülte / Bölüm Adı]"
        },
        {
          "hint": "",
          "key": "unvan_gorev",
          "label": "Unvan / Görev",
          "sample": "[Unvan / Görev]"
        },
        {
          "hint": "",
          "key": "teblig_tarihi",
          "label": "Tebliğ Tarihi",
          "sample": "[Tebliğ Tarihi: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "yazi_sayisi",
          "label": "Görevlendirme Yazı Tarih ve EBYS No",
          "sample": "[Yazı Tarih ve EBYS Sayı No]"
        },
        {
          "hint": "",
          "key": "gorevlendirilen_birim",
          "label": "Görevlendirilen Birim",
          "sample": "[Görevlendirilen Birim]"
        },
        {
          "hint": "",
          "key": "gorev_suresi",
          "label": "Süre / Süresiz",
          "sample": "[Süre / Süresiz]"
        },
        {
          "hint": "",
          "key": "zamansal_baglanti",
          "label": "Varsa Zamansal Bağlantı Notu",
          "sample": "[Varsa önceki itiraz/sendikal/etik başvuru tarih ve kayıt numarası ile bağlantı notu]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "sicil_no",
          "label": "Unvan / Sicil No",
          "sample": "[Unvan / Sicil No]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Tebliğ edilen 13/b-4 görevlendirme yazısı kopyası]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Varsa önceki görevlendirme yazıları veya yürütülen ders/proje belgeleri]"
        }
      ],
      "id": 9,
      "legislation": "2547 Sayılı Kanun m. 13/b-4 ve İYUK (m. 7, m. 11)",
      "specific_note": "Kadro birimi ihtiyacı, gidilen birimdeki somut hizmet gereği ve sürenin belirsizliği açıkça vurgulanmalıdır.",
      "title": "2547 m. 13/b-4 Görevlendirme Gerekçe ve Yeniden Değerlendirme"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'ne\n\nKonu: 5378 Sayılı Kanun, 27672 Sayılı RG Yönetmeliği ve 6701 Sayılı Kanun\n      Kapsamında Makul Düzenleme ve Erişilebilirlik Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu} ({no_sicil}) olarak bulunmaktayım.\n{rapor_bilgisi} uyarınca eğitim/çalışma faaliyetlerimi eşit koşullarda\nsürdürebilmem için erişilebilirlik ve makul düzenleme ihtiyacı doğmuştur.\n\nMevcut Durum ve Erişilebilirlik Engeli:\n- {engel_durumu}\n- Önceki başvuru / bildirim (varsa): {onceki_basvuru}\n\nTalep Edilen Somut ve Ölçülebilir Makul Düzenleme:\n- {talep_duzenleme}\n\n5378 sayılı Engelliler Hakkında Kanun, 14 Ağustos 2010 tarihli ve 27672 sayılı\nResmî Gazete'de yayımlanan Yükseköğretim Kurumları Engelliler Danışma ve\nKoordinasyon Yönetmeliği ile 6701 sayılı Türkiye İnsan Hakları ve Eşitlik\nKurumu Kanunu (makul düzenleme yükümlülüğü ve ayrımcılık yasağı) çerçevesinde;\nkişisel sağlık verilerimin gizliliği gözetilerek yukarıdaki makul düzenlemelerin\nuygulanmasını ve alınacak kararın/takvimin tarafıma yazılı olarak bildirilmesini\narz ederim.\n\n*(İşbu başvuru, 6701 sayılı Kanun'un 17/2 maddesi uyarınca gerekli hâllerde\nmuhataba ön başvuru niteliğindedir.)*\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci / Sicil No: {no_sicil}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "Sınav, dönem başı veya görev değişikliği öncesinde başvurun; ret/cevapsızlık hâlinde TİHEK ön başvuru süresi 30 gündür (6701 m. 17/2).",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Rektörlük / Engelli Öğrenci Birimi / Personel Daire Başkanlığı]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Fakülte / Enstitü / Bölüm / Birim",
          "sample": "[Birim Adı]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Akademik Personel / İdari Personel]"
        },
        {
          "hint": "",
          "key": "no_sicil",
          "label": "Öğrenci No / Sicil No",
          "sample": "[Öğrenci No / Sicil No]"
        },
        {
          "hint": "",
          "key": "rapor_bilgisi",
          "label": "Dayanak Rapor Bilgisi (gizli veri eklemeden)",
          "sample": "[Engellilik/sağlık kurulu raporu tarih ve kurumu]"
        },
        {
          "hint": "",
          "key": "engel_durumu",
          "label": "Mevcut Erişilebilirlik Engeli",
          "sample": "[Fiziksel erişim / sınav süresi ve ortamı / yardımcı teknoloji / görev yeri uyarlaması]"
        },
        {
          "hint": "",
          "key": "talep_duzenleme",
          "label": "Talep Edilen Somut Makul Düzenleme",
          "sample": "[Örn. zemin kat derslik/ofis, ek sınav süresi, ekran okuyucu uyumlu materyal, esnek/uzaktan erişim]"
        },
        {
          "hint": "",
          "key": "onceki_basvuru",
          "label": "Önceki Sözlü/Yazılı Başvuru (varsa)",
          "sample": "[GG.AA.YYYY tarihli başvuru / EBYS No]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Gerekli görülen ölçüde güncel sağlık/engellilik raporu örneği (kapalı zarf / Kişisel Veri gizliliği gözetilerek)]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Varsa önceki yazışma veya Engelli Öğrenci Birimi değerlendirme formu]"
        }
      ],
      "id": 10,
      "legislation": "5378 s. Kanun, 27672 s. RG Yönetmeliği ve 6701 s. Kanun",
      "specific_note": "6701 sayılı Kanun kapsamında makul düzenleme yapılmaması başlı başına ayrımcılık türüdür; somut düzenlemeyi ölçülebilir tanımlayın.",
      "title": "Engelli Öğrenci/Personel Makul Düzenleme ve Erişilebilirlik"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'ne\n\nKonu: Doğum / Süt / Bakım İzni Sonrası Görev, Çalışma Koşulları ve Mali\n      Hakların İadesi Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu_unvan} olarak görev yapmaktayım.\n{izin_turu} kapsamında yasal iznimi kullanarak {donus_tarihi} tarihinde\ngörevime dönmüş bulunmaktayım.\n\nİzin kullanımım / göreve dönüşüm sonrasında tarafımla ilgili olarak aşağıdaki\ndeğişiklik ve hak kayıpları yaşanmıştır:\n- {hak_kaybi}\n\n{statu_mevzuat}, 2547 sayılı Yükseköğretim Kanunu'nun ilgili hükümleri,\n2025/3 sayılı Cumhurbaşkanlığı Genelgesi ve 6701 sayılı Kanun'un ayrımcılık\nyasağı hükümleri (cinsiyet, medeni hâl ve ailevi yükümlülükler temelli farklı\nmuamele yasağı) çerçevesinde;\n\n1. {talep_ozeti},\n2. Yasal izin kullanımına bağlı hiçbir dezavantajlı uygulama veya yaptırım\n   tesis edilmemesinin sağlanması,\n3. Talebim hakkında tesis edilen işlemin gerekçeleriyle birlikte tarafıma\n   yazılı olarak bildirilmesi\n\nhususunda gereğini arz ederim.\n\n*(İşbu başvuru, gerekli hâllerde 6701 sayılı Kanun'un 17/2 maddesi uyarınca\nmuhataba ön başvuru niteliğindedir.)*\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nStatü / Unvan / Sicil No: {statu_unvan}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "İzin dönüşü fiili değişiklikten itibaren İYUK (60 gün) ve TİHEK ön başvuru (30 gün) sürelerini takip edin.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Rektörlük / Fakülte Dekanlığı / Personel Daire Başkanlığı]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Görev Birimi / Bölüm",
          "sample": "[Birim / Fakülte / Bölüm Adı]"
        },
        {
          "hint": "",
          "key": "statu_unvan",
          "label": "Statü / Unvan / Sicil No",
          "sample": "[Statü / Unvan / Sicil No]"
        },
        {
          "hint": "",
          "key": "izin_turu",
          "label": "Kullanılan İzin Türü ve Tarihleri",
          "sample": "[Doğum/analık izni / süt izni / yarım çalışma / ücretsiz bakım izni: GG.AA.YYYY - GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "donus_tarihi",
          "label": "Göreve Dönüş Tarihi",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "hak_kaybi",
          "label": "Tespit Edilen Hak / Görev Kaybı",
          "sample": "[Görev/ders/oda değişikliği, nöbet muafiyeti ihlali, hazırlık ödeneği veya ek ödeme kesintisi vb.]"
        },
        {
          "hint": "",
          "key": "statu_mevzuat",
          "label": "Statüye Göre İlgili Hükümler",
          "sample": "[657 m. 104, 108 ve Ek m. 43 / 4857 m. 74 ve TBK m. 417]"
        },
        {
          "hint": "",
          "key": "talep_ozeti",
          "label": "İade / Düzeltme Talebi",
          "sample": "[Önceki görev, ders/çalışma düzeni ve eksik ödenen mali hakların iadesi; süt/bakım izni saatlerinin güvenceye alınması]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[İzin onay ve göreve başlama yazısı kopyaları]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Varsa görev/ders/nöbet çizelgesi veya bordro/ödeme kesintisi belgesi]"
        }
      ],
      "id": 11,
      "legislation": "657 s. Kanun m. 104, 108 / 4857 s. Kanun m. 74, 2547 ve 6701 s. Kanun",
      "specific_note": "Nöbet/ders yükü, hazırlık ödeneği gibi mali hak kesintileri ve önceki oda/görev koşullarının iadesini ayrı ayrı listeleyin.",
      "title": "Doğum / Süt / Bakım İzni Sonrası Hak ve Görev İadesi"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'ne\n\nKonu: Staj / Klinik Rotasyon Yetki Boşluğu Bildirimi ve Güvenli Rotasyon\n      Değişikliği Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu} olarak öğrenim görmekteyim.\n{rotasyon_donemi} döneminde {ev_sahibi_kurum} nezdinde yürütülen staj / klinik\nrotasyon / saha uygulaması sırasında aşağıdaki sorunlar yaşanmıştır:\n- {olay_ozeti}\n\n3308 sayılı Kanun, 5510 sayılı Kanun m. 5/b, 6331 sayılı İSG Kanunu, 6098\nsayılı TBK m. 417 ve 2025/3 sayılı Cumhurbaşkanlığı Genelgesi kapsamında;\n\n1. Staj/rotasyon kapsamı ve yetki sınırlarının ev sahibi kurumla yazılı olarak\n   netleştirilmesini (ikili kanal bildirimi),\n2. Dönem veya kredi kaybı oluşmaksızın misillemesiz rotasyon/staj yeri\n   değişikliği veya güvenli uygulama planı oluşturulmasını,\n3. Başvurumun gizlilik ilkesi gözetilerek değerlendirilmesini ve sonucun\n   tarafıma yazılı olarak bildirilmesini\n\narz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci No: {ogrenci_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "Acil güvenlik/İSG riskinde beklemeksizin aynı gün yazılı bildirim yapın; olağan değişiklikte rotasyon takviminden önce başvurun.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Fakülte / Dekanlık / Staj ve Uygulama Koordinatörlüğü]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Bölüm / Program / Anabilim Dalı",
          "sample": "[Bölüm / Program / Anabilim Dalı]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Uzmanlık Öğrencisi / Stajyer]"
        },
        {
          "hint": "",
          "key": "rotasyon_donemi",
          "label": "Staj / Rotasyon Dönemi",
          "sample": "[Başlangıç - Bitiş Tarihi]"
        },
        {
          "hint": "",
          "key": "ev_sahibi_kurum",
          "label": "Ev Sahibi Kurum / Birim",
          "sample": "[Ev Sahibi Kurum / Klinik / İşletme]"
        },
        {
          "hint": "",
          "key": "olay_ozeti",
          "label": "Tarihli Olay Özeti (PII/Hasta Verisi Yok)",
          "sample": "[GG.AA.YYYY]: [Kapsam dışı yük, nöbet/dinlenme ihlali veya güvenlik riski]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "ogrenci_no",
          "label": "Öğrenci No",
          "sample": "[Öğrenci No]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Staj / klinik rotasyon görev planı veya protokol kopyası]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Tarihli olay günlüğü özeti (hasta/üçüncü kişi verisi arındırılmış)]"
        }
      ],
      "id": 12,
      "legislation": "3308 s. Kanun, 5510 m. 5/b, 6331 s. İSG Kanunu, 6098 TBK m. 417",
      "specific_note": "İkili başvuru kanalı (üniversite + ev sahibi kurum) kullanın; klinik vaka notlarında hasta verisi/PII bulundurmayın.",
      "title": "Staj, Klinik Rotasyon ve Güvenli Rotasyon Değişikliği Talebi"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'na\n\nKonu: Yapay Zekâ Tespit Aracı Skoruna Dayalı İşleme İtiraz ve\n      Gerekçeli / Canlı Değerlendirme Talebi\n\n{tarih}\n\n{program_adi} programı {ogrenci_no} numaralı öğrencisiyim. {donem} döneminde\nteslim ettiğim {calisma_adi} çalışmasına ilişkin olarak {bildirim_tarihi}\ntarihinde {arac_adi} çıktısına dayanılarak {islem_turu} bildirimi tarafıma\niletilmiştir.\n\nOlasılıksal yapay zekâ tespit araçları kesin kanıt niteliği taşımamakta olup\nözellikle akademik kalıp ifadelerde yanlış pozitif sonuçlar üretebilmektedir.\nSöz konusu çalışma özgün olarak hazırlanmış olup yazım sürecine ait sürüm\ngeçmişi ve araştırma notları ekte sunulmaktadır.\n\n2547 sayılı Kanun m. 54 uyarınca savunma ve adil inceleme hakkım kapsamında;\n1. Kullanılan tespit aracının raporunun, sürüm bilgisinin ve esas alınan\n   yönetmelik/rubrik hükmünün tarafıma yazılı olarak bildirilmesini,\n2. Ekteki zaman damgalı sürüm geçmişi, literatür notları ve kaynakçanın\n   değerlendirmeye alınmasını,\n3. Gerekirse tarafsız ikinci okuyucu huzurunda canlı/sözlü akademik doğrulama\n   görüşmesi yapılmasını,\n4. Sonucun gerekçeli ve yazılı olarak bildirilmesini\n\narz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci No: {ogrenci_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "İtiraz/savunma süresi bildirimden itibaren yönetmelikte belirtilen sürede (genellikle 3–7 iş günü) kullanılmalıdır.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Fakülte / Enstitü / Bölüm Başkanlığı / Disiplin Komisyonu]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "program_adi",
          "label": "Bölüm / Program Adı",
          "sample": "[Bölüm / Program Adı]"
        },
        {
          "hint": "",
          "key": "ogrenci_no",
          "label": "Öğrenci No",
          "sample": "[Öğrenci No]"
        },
        {
          "hint": "",
          "key": "donem",
          "label": "Akademik Yıl / Dönem",
          "sample": "[Akademik Yıl / Dönem]"
        },
        {
          "hint": "",
          "key": "calisma_adi",
          "label": "Ders / Ödev / Tez Taslağı",
          "sample": "[Ders Kodu / Çalışma Adı]"
        },
        {
          "hint": "",
          "key": "bildirim_tarihi",
          "label": "Bildirim Tarihi",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "arac_adi",
          "label": "Tespit Aracı Adı",
          "sample": "[Yapay zekâ tespit aracı adı]"
        },
        {
          "hint": "",
          "key": "islem_turu",
          "label": "İtiraz Edilen İşlem",
          "sample": "[not sıfırlama / intihal şüphesi / disiplin işlemi]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Zaman damgalı taslak/sürüm geçmişi özeti]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Okuma notları, kaynakça ve ham çalışma çıktıları]"
        }
      ],
      "id": 13,
      "legislation": "2547 sayılı Kanun m. 54 ve İlgili Sınav/Değerlendirme Yönetmeliği",
      "specific_note": "Olasılıksal tespit skoru tek başına kesin delil değildir; sürüm geçmişi, literatür notları ve canlı doğrulama görüşmesi talep edin.",
      "title": "Yapay Zekâ Tespit Aracı (AI Detector) Usuli İtiraz Dilekçesi"
    },
    {
      "body": "T.C.\n{universite_adi}\n{muhatap_birim}'ne\n\nKonu: Başvuru Sonrası Misilleme Bildirimi ve Koruyucu Dondurma\n      (Standstill) Tedbiri Talebi\n\n{tarih}\n\nKurumunuz {birim_adi} bünyesinde {statu} olarak görev yapmaktayım / öğrenim\ngörmekteyim. {onceki_tarih} tarihli ve {onceki_ebys} sayılı iyi niyetli\nbaşvurumun / tanıklığımın ardından aşağıdaki olumsuz işlem ortaya çıkmıştır:\n- {misilleme_ozeti}\n\n6 Mart 2025 tarihli 2025/3 sayılı Cumhurbaşkanlığı Genelgesi, {statu_mevzuat}\nve 6701 sayılı Kanun hükümleri uyarınca başvuru veya tanıklık nedeniyle\ncezalandırıcı/dışlayıcı işlem tesis edilemez. Bu kapsamda;\n\n1. İnceleme sonuçlanıncaya kadar hakkımdaki {dondurulacak_islem} işleminin\n   geçici olarak dondurulmasını (standstill),\n2. İnceleme ve karar süreçlerinde çıkar çatışması bulunan kişilerin\n   görevlendirilmemesini,\n3. Başvurumun 30., 60. ve 180. gün misilleme izleme takvimine alınmasını ve\n   yapılan işlemin gerekçeli olarak tarafıma yazılı bildirilmesini\n\narz ederim.\n\nSaygılarımla.\n\nAd Soyad: {ad_soyad}\nÖğrenci / Sicil No: {sicil_ogrenci_no}\nKurumsal E-posta: {eposta}\nİmza:\n\nEkler:\n1. {ek_1}\n2. {ek_2}",
      "deadline_note": "Misilleme göstergesi ortaya çıktıktan sonra gecikmeksizin başvurun; 30/60/180 gün izleme takvimi talep edin.",
      "fields": [
        {
          "hint": "",
          "key": "universite_adi",
          "label": "Üniversite Adı",
          "sample": "[Üniversite Adı]"
        },
        {
          "hint": "",
          "key": "muhatap_birim",
          "label": "Muhatap Birim",
          "sample": "[Rektörlük / Kampüs Ombudsmanlık / Psikolojik Tacizle Mücadele Birimi]"
        },
        {
          "hint": "",
          "key": "tarih",
          "label": "Tarih",
          "sample": "[Tarih: GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "birim_adi",
          "label": "Birim / Fakülte / Enstitü",
          "sample": "[Birim / Fakülte / Enstitü / Bölüm]"
        },
        {
          "hint": "",
          "key": "statu",
          "label": "Statü",
          "sample": "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"
        },
        {
          "hint": "",
          "key": "onceki_tarih",
          "label": "Önceki Başvuru Tarihi",
          "sample": "[GG.AA.YYYY]"
        },
        {
          "hint": "",
          "key": "onceki_ebys",
          "label": "Önceki EBYS / Kayıt No",
          "sample": "[EBYS / Kayıt No]"
        },
        {
          "hint": "",
          "key": "misilleme_ozeti",
          "label": "Misilleme İşlemi Özeti",
          "sample": "[Tarihli görev/jüri/not/oda/erişim veya sözleşme değişikliği]"
        },
        {
          "hint": "",
          "key": "dondurulacak_islem",
          "label": "Dondurulması İstenen İşlem",
          "sample": "[not / jüri / görevlendirme / sözleşme / erişim değişikliği]"
        },
        {
          "hint": "",
          "key": "statu_mevzuat",
          "label": "Statüye Göre İlgili Kanun",
          "sample": "[657 m. 21 / 2547 / 4857 ve TBK m. 417]"
        },
        {
          "hint": "",
          "key": "ad_soyad",
          "label": "Ad Soyad",
          "sample": "[Ad Soyad]"
        },
        {
          "hint": "",
          "key": "sicil_ogrenci_no",
          "label": "Öğrenci / Sicil No",
          "sample": "[Öğrenci veya Sicil No]"
        },
        {
          "hint": "",
          "key": "eposta",
          "label": "Kurumsal E-posta",
          "sample": "ad.soyad@ornek.edu.tr"
        },
        {
          "hint": "",
          "key": "ek_1",
          "label": "Ek 1",
          "sample": "[Önceki başvuru/tanıklık belgesi ve EBYS kayıt numarası]"
        },
        {
          "hint": "",
          "key": "ek_2",
          "label": "Ek 2",
          "sample": "[Başvuru öncesi ve sonrası durumu gösteren tarihli belgeler]"
        }
      ],
      "id": 14,
      "legislation": "2025/3 s. Cumhurbaşkanlığı Genelgesi, 657 m. 21, 6701, 6098 TBK m. 417",
      "specific_note": "Önceki başvurunun EBYS numarası ile başvuru öncesi/sonrası değişimi gösteren tarihli belgeleri mutlaka ekleyin.",
      "title": "Başvuru Sonrası Misilleme Bildirimi ve Koruyucu Dondurma (Standstill)"
    }
  ],
  "disclaimer_header": "================================================================================\nHUKUKİ SORUMLULUK REDDİ VE EBYS KAYIT HATIRLATMASI\n--------------------------------------------------------------------------------\n1. Bu metin yalnızca genel yapısal bir taslaktır; hukuki danışmanlık yerine\n   geçmez. Başvuru öncesinde üniversitenizin ilgili yönetmeliğini, yetkili\n   birimini ve güncel mevzuat/dava açma sürelerini mutlaka kontrol edin.\n2. Dilekçenizi mutlaka tarih ve EVRAK KAYIT / EBYS NUMARASI alarak teslim edin\n   ve imzalı/onaylı bir kopyasını saklayın.\n3. Gizlilik Notu: Bu araç %100 yerel çalışır; ağ bağlantısı veya telemetri\n   kullanmaz. Gerçek kişisel verilerinizi doldurduğunuz dosyaları herkese açık\n   depo veya platformlara yüklemeyin.\n================================================================================",
  "iletisim": [
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Ders / Proje / Tez Adı] — [GG.AA.YYYY] Tarihli Görüşme ve Kapsam Güncellemesi Teyidi\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde [ofisinizde / çevrim içi toplantıda / laboratuvarda]\ngerçekleştirdiğimiz görüşmede konuştuğumuz kapsam değişikliklerini doğru\nanladığımdan emin olmak amacıyla aşağıda kısaca özetliyorum:\n\n- Önceki kapsam / teslim planı: [Önceki beklenti ve tarih]\n- Güncellenen kapsam / ek talep: [Yeni görev, başlık veya içerik]\n- Konuşulan yeni teslim / kontrol tarihi: [GG.AA.YYYY]\n\nBu özetle örtüşmeyen ya da düzeltilmesini uygun gördüğünüz bir nokta varsa\n[GG.AA.YYYY] tarihine kadar dönüş yapabilirseniz planlamamı buna göre\ngüncellemek isterim. Herhangi bir ek not olmaması hâlinde çalışmayı yukarıdaki\nkapsam doğrultusunda sürdüreceğim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Öğrenci No veya Görev Rolü]\nad.soyad@ornek.edu.tr",
      "id": 1,
      "purpose": "Sözlü olarak talep edilen yeni görev, tez/proje yön değişikliği veya teslim tarihi güncellemesini karşılıklı netlik sağlamak için yazılı kayda geçirmek.",
      "title": "Sözlü Kapsam Değişikliğini Yazılı Teyit Etme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Ders / Proje / Tez Adı] — [GG.AA.YYYY] Tarihli Görüşme ve Kapsam Güncellemesi Teyidi\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde [ofisinizde / çevrim içi toplantıda / laboratuvarda]\ngerçekleştirdiğimiz görüşmede konuştuğumuz kapsam değişikliklerini doğru\nanladığımdan emin olmak amacıyla aşağıda kısaca özetliyorum:\n\n- Önceki kapsam / teslim planı: [Önceki beklenti ve tarih]\n- Güncellenen kapsam / ek talep: [Yeni görev, başlık veya içerik]\n- Konuşulan yeni teslim / kontrol tarihi: [GG.AA.YYYY]\n\nBu özetle örtüşmeyen ya da düzeltilmesini uygun gördüğünüz bir nokta varsa\n[GG.AA.YYYY] tarihine kadar dönüş yapabilirseniz planlamamı buna göre\ngüncellemek isterim. Herhangi bir ek not olmaması hâlinde çalışmayı yukarıdaki\nkapsam doğrultusunda sürdüreceğim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Öğrenci No veya Görev Rolü]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Ders Kodu - Ders Adı] — [Sınav / Ödev / Proje] Değerlendirme Ölçütü ve Geri Bildirim Talebi\n\nSayın [Unvan / Ad Soyad],\n\n[Akademik Yıl / Dönem] döneminde yürüttüğünüz [Ders Kodu - Ders Adı] dersinin\n[Sınav / Ödev / Proje] değerlendirmesinde aldığım not sistemde [Not] olarak\ngörüntülenmektedir.\n\nÇalışmamı geliştirebilmek ve değerlendirme sürecini doğru anlayabilmek adına;\n- Kullanılan değerlendirme ölçütlerini / puan dağılımını (rubriği),\n- Kendi çalışmamda puan kırılan veya eksik görülen bölümlere ilişkin kısa\n  geri bildiriminizi\n\npaylaşabilirseniz çok memnun olurum. Uygunsanız [gün/saat aralığı] ofis\nsaatinizde de çalışmam üzerinden kısaca değerlendirme yapabiliriz.\n\nZamanınız ve dönüşünüz için şimdiden teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Program / Öğrenci No]\nad.soyad@ornek.edu.tr",
      "id": 2,
      "purpose": "İlan edilmiş ölçütler dışında verilen veya gerekçesi açıklanmayan sınav/ödev/proje notuna ilişkin saygılı ve nesnel açıklama talep etmek. *(Resmî itiraz süresi işliyorsa bu mesajı süre bitmeden önce evrak kayıtlı dilekçe ile tamamlamayı unutmayın.)*",
      "title": "Önceden İlan Edilmeyen / Gerekçesiz Not İçin Rubrik ve Geri Bildirim İsteme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Ders Kodu - Ders Adı] — [Sınav / Ödev / Proje] Değerlendirme Ölçütü ve Geri Bildirim Talebi\n\nSayın [Unvan / Ad Soyad],\n\n[Akademik Yıl / Dönem] döneminde yürüttüğünüz [Ders Kodu - Ders Adı] dersinin\n[Sınav / Ödev / Proje] değerlendirmesinde aldığım not sistemde [Not] olarak\ngörüntülenmektedir.\n\nÇalışmamı geliştirebilmek ve değerlendirme sürecini doğru anlayabilmek adına;\n- Kullanılan değerlendirme ölçütlerini / puan dağılımını (rubriği),\n- Kendi çalışmamda puan kırılan veya eksik görülen bölümlere ilişkin kısa\n  geri bildiriminizi\n\npaylaşabilirseniz çok memnun olurum. Uygunsanız [gün/saat aralığı] ofis\nsaatinizde de çalışmam üzerinden kısaca değerlendirme yapabiliriz.\n\nZamanınız ve dönüşünüz için şimdiden teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Program / Öğrenci No]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Talep Konusu] Hakkında Görev Kapsamı ve Planlama Netleştirmesi\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde ilettiğiniz [kısa ve yorumsuz talep tanımı] talebinizi\naldım.\n\nMevcut [görev tanımım / burs sözleşmem / eğitim programı kapsamım] ve\nsürdürmekte olduğum [ana akademik/idari sorumluluklar] nedeniyle bu talebi\nyerine getirmem mümkün görünmemektedir. Söz konusu işin [ilgili idari birim /\nsekreterlik / uygun görevli] üzerinden yürütülmesinin daha sağlıklı olacağını\ndüşünüyorum.\n\nEğer bu talebin mevcut [görev tanımım / proje iş paketim] kapsamında olduğunu\ndeğerlendiriyorsanız, hangi iş kalemi ve öncelik altında planlanması gerektiği\nkonusunda yazılı yönlendirmenizi rica ederim.\n\nAnlayışınız için teşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
      "id": 3,
      "purpose": "Öğrencilik, araştırma görevliliği, bursiyerlik veya görev tanımı kapsamı dışında kalan kişisel ya da idari talepleri gerilimi tırmandırmadan netleştirmek ve sınır koymak.",
      "title": "Kapsam Dışı Kişisel veya İdari İşi Nazikçe Netleştirme / Reddetme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Talep Konusu] Hakkında Görev Kapsamı ve Planlama Netleştirmesi\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde ilettiğiniz [kısa ve yorumsuz talep tanımı] talebinizi\naldım.\n\nMevcut [görev tanımım / burs sözleşmem / eğitim programı kapsamım] ve\nsürdürmekte olduğum [ana akademik/idari sorumluluklar] nedeniyle bu talebi\nyerine getirmem mümkün görünmemektedir. Söz konusu işin [ilgili idari birim /\nsekreterlik / uygun görevli] üzerinden yürütülmesinin daha sağlıklı olacağını\ndüşünüyorum.\n\nEğer bu talebin mevcut [görev tanımım / proje iş paketim] kapsamında olduğunu\ndeğerlendiriyorsanız, hangi iş kalemi ve öncelik altında planlanması gerektiği\nkonusunda yazılı yönlendirmenizi rica ederim.\n\nAnlayışınız için teşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "### Kibar Takip #1 (İlk Teslimden Sonra Makul Süre Geçtiğinde)\n\nKime: ad.soyad@ornek.edu.tr\nKonu: Hatırlatma: [Tez / Bölüm Başlığı] Taslağı (Gönderim: [GG.AA.YYYY])\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde iletmiş olduğum [Tez Bölümü / Taslak Adı] başlıklı\nçalışmamla ilgili geri bildirim sürecini kısaca hatırlatmak istedim.\n\nAkademik takvimimdeki [sıradaki teslim / jüri / savunma / rapor] tarihi\n[GG.AA.YYYY] olduğundan, gerekli düzenlemelere zamanında başlayabilmem için\nuygun olduğunuzda kısa görüşlerinizi veya tahmini dönüş tarihinizi\npaylaşabilirseniz çok sevinirim.\n\nYoğun programınızda zaman ayırdığınız için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Anabilim Dalı / Öğrenci No]\nad.soyad@ornek.edu.tr\n\n---\n\n### Kibar Takip #2 (Önceki Hatırlatmaya Rağmen Yanıt Alınamadığında)\n\nKime: ad.soyad@ornek.edu.tr\nKonu: İkinci Hatırlatma ve Takvim Planlaması: [Tez / Bölüm Başlığı]\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde gönderdiğim [Tez Bölümü / Taslak Adı] taslağı ve\n[GG.AA.YYYY] tarihli takip e-postama henüz dönüş alamadığım için süreci\nyeniden paylaşmak istedim. İlgili dosyanın güncel kopyasını kolaylık olması\nadına ekte tekrar iletiyorum.\n\n[Enstitü / Program] takvimindeki [tarih] eşiğini kaçırmamak adına,\n[GG.AA.YYYY] tarihine kadar yazılı değerlendirme veya kısa bir görüşme tarihi\nbelirleyebilir miyiz? Programınız bu dönemde uygun değilse çalışma planımı\naksatmadan nasıl ilerlememi önerdiğinizi paylaşmanızı rica ederim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Anabilim Dalı / Öğrenci No]\nad.soyad@ornek.edu.tr\n\nEk: [Dosya Adı_vX_GGAAYYYY]",
      "id": 4,
      "purpose": "Teslim edilmiş tez/bölüm/rapor taslağına geri dönüş geciktiğinde süreci yapıcı biçimde takip etmek ve zaman damgalı ilerleme kaydı oluşturmak.",
      "title": "Uzun Süre Yanıtsız Kalan Tez Taslağını Hatırlatma (Kibar Takip #1 ve #2)",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: Hatırlatma: [Tez / Bölüm Başlığı] Taslağı (Gönderim: [GG.AA.YYYY])\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde iletmiş olduğum [Tez Bölümü / Taslak Adı] başlıklı\nçalışmamla ilgili geri bildirim sürecini kısaca hatırlatmak istedim.\n\nAkademik takvimimdeki [sıradaki teslim / jüri / savunma / rapor] tarihi\n[GG.AA.YYYY] olduğundan, gerekli düzenlemelere zamanında başlayabilmem için\nuygun olduğunuzda kısa görüşlerinizi veya tahmini dönüş tarihinizi\npaylaşabilirseniz çok sevinirim.\n\nYoğun programınızda zaman ayırdığınız için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Anabilim Dalı / Öğrenci No]\nad.soyad@ornek.edu.tr",
          "label": "Kibar Takip #1 (İlk Teslimden Sonra Makul Süre Geçtiğinde)"
        },
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: İkinci Hatırlatma ve Takvim Planlaması: [Tez / Bölüm Başlığı]\n\nSayın [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde gönderdiğim [Tez Bölümü / Taslak Adı] taslağı ve\n[GG.AA.YYYY] tarihli takip e-postama henüz dönüş alamadığım için süreci\nyeniden paylaşmak istedim. İlgili dosyanın güncel kopyasını kolaylık olması\nadına ekte tekrar iletiyorum.\n\n[Enstitü / Program] takvimindeki [tarih] eşiğini kaçırmamak adına,\n[GG.AA.YYYY] tarihine kadar yazılı değerlendirme veya kısa bir görüşme tarihi\nbelirleyebilir miyiz? Programınız bu dönemde uygun değilse çalışma planımı\naksatmadan nasıl ilerlememi önerdiğinizi paylaşmanızı rica ederim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Anabilim Dalı / Öğrenci No]\nad.soyad@ornek.edu.tr\n\nEk: [Dosya Adı_vX_GGAAYYYY]",
          "label": "Kibar Takip #2 (Önceki Hatırlatmaya Rağmen Yanıt Alınamadığında)"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr (Örn. İlgili Birim Evrak Kayıt / Sekreterlik)\nKonu: [GG.AA.YYYY] Tarihinde Elden Teslim Edilen Dilekçenin EBYS Kayıt Numarası Talebi\n\nSayın Yetkili / [Birim Adı],\n\n[GG.AA.YYYY] tarihinde saat [SS:DD] civarında [Birim / Oda / Banko]'ya elden\nteslim etmiş olduğum \"[Dilekçe Konusu]\" başlıklı imzalı dilekçemin EBYS\n(evrak kayıt) tarih ve sayı bilgisini süreç takibi yapabilmem amacıyla rica\nediyorum.\n\nEğer belge henüz kayıt altına alınmadıysa işlemin tamamlanmasının ardından\nkayıt numarasının bu e-posta adresine bildirilmesini, gerekirse ıslak/e-imzalı\nnüshayı yeniden sunabilmem için bilgi verilmesini arz ederim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Öğrenci / Sicil No (gerekiyorsa)]\nad.soyad@ornek.edu.tr",
      "id": 5,
      "purpose": "Elden teslim edilmiş dilekçeye alındı belgesi / evrak kayıt numarası verilmediğinde resmî takip izi oluşturmak.",
      "title": "Elden Teslim Edilen Dilekçe İçin EBYS Evrak Kayıt Numarası Talep Etme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr (Örn. İlgili Birim Evrak Kayıt / Sekreterlik)\nKonu: [GG.AA.YYYY] Tarihinde Elden Teslim Edilen Dilekçenin EBYS Kayıt Numarası Talebi\n\nSayın Yetkili / [Birim Adı],\n\n[GG.AA.YYYY] tarihinde saat [SS:DD] civarında [Birim / Oda / Banko]'ya elden\nteslim etmiş olduğum \"[Dilekçe Konusu]\" başlıklı imzalı dilekçemin EBYS\n(evrak kayıt) tarih ve sayı bilgisini süreç takibi yapabilmem amacıyla rica\nediyorum.\n\nEğer belge henüz kayıt altına alınmadıysa işlemin tamamlanmasının ardından\nkayıt numarasının bu e-posta adresine bildirilmesini, gerekirse ıslak/e-imzalı\nnüshayı yeniden sunabilmem için bilgi verilmesini arz ederim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Öğrenci / Sicil No (gerekiyorsa)]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nBilgi (Gerekliyse): [Diğer katılımcı rollerine ait kurumsal adresler]\nKonu: Özet / Aksiyon Maddeleri: [Toplantı Konusu] ([GG.AA.YYYY])\n\nSayın Katılımcılar / [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde [SS:DD–SS:DD] arasında gerçekleştirdiğimiz\n[Toplantı Konusu] görüşmesine dair aldığım kısa notları ortak takip amacıyla\npaylaşıyorum:\n\n**Görüşülen Başlıklar ve Kararlar:**\n1. [Karar veya netleştirilen nokta 1]\n2. [Karar veya netleştirilen nokta 2]\n\n**Aksiyon Maddeleri ve Tarihler:**\n- [Görev 1] — Sorumlu: [Rol / Ad Soyad] — Hedef tarih: [GG.AA.YYYY]\n- [Görev 2] — Sorumlu: [Rol / Ad Soyad] — Hedef tarih: [GG.AA.YYYY]\n\n**Açık Kalan / Onay Bekleyen Konu:**\n- [Varsa henüz karara bağlanmayan soru veya talep]\n\nEksik ya da farklı hatırlanan bir madde varsa [GG.AA.YYYY] tarihine kadar\nbildirirseniz notu güncelleyebilirim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\nad.soyad@ornek.edu.tr",
      "id": 6,
      "purpose": "Önemli kararlar alınan danışmanlık, proje veya idari görüşme sonrasında tarafların üzerinde mutabık kaldığı adımları kayıt altına almak.",
      "title": "Gerçekleşen Kritik Toplantı Sonrasında Kısa Tutanak / Özet Paylaşma",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nBilgi (Gerekliyse): [Diğer katılımcı rollerine ait kurumsal adresler]\nKonu: Özet / Aksiyon Maddeleri: [Toplantı Konusu] ([GG.AA.YYYY])\n\nSayın Katılımcılar / [Unvan / Ad Soyad],\n\n[GG.AA.YYYY] tarihinde [SS:DD–SS:DD] arasında gerçekleştirdiğimiz\n[Toplantı Konusu] görüşmesine dair aldığım kısa notları ortak takip amacıyla\npaylaşıyorum:\n\n**Görüşülen Başlıklar ve Kararlar:**\n1. [Karar veya netleştirilen nokta 1]\n2. [Karar veya netleştirilen nokta 2]\n\n**Aksiyon Maddeleri ve Tarihler:**\n- [Görev 1] — Sorumlu: [Rol / Ad Soyad] — Hedef tarih: [GG.AA.YYYY]\n- [Görev 2] — Sorumlu: [Rol / Ad Soyad] — Hedef tarih: [GG.AA.YYYY]\n\n**Açık Kalan / Onay Bekleyen Konu:**\n- [Varsa henüz karara bağlanmayan soru veya talep]\n\nEksik ya da farklı hatırlanan bir madde varsa [GG.AA.YYYY] tarihine kadar\nbildirirseniz notu güncelleyebilirim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Konu Adı] — Yanıt ve Çalışma Saatleri Planlaması Hakkında\n\nSayın [Unvan / Ad Soyad],\n\n[Gün / tarih ve saat]'te ilettiğiniz [kısa konu] mesajınızı mesai başlangıcında\ngördüm. Talebinizi [GG.AA.YYYY, saat/gün] itibarıyla ele alarak size güncel\ndurumu paylaşacağım.\n\nİletişimin daha düzenli ilerleyebilmesi ve hiçbir mesajın gözden kaçmaması\nadına, acil güvenlik veya kritik sistem kesintisi niteliğinde olmayan talepleri\nresmî e-posta üzerinden ve [hafta içi 09.00–17.00 / belirlenmiş mesai saatleri]\nçerçevesinde takip etmeye özen gösteriyorum. Gerçekten acil bir tarih veya\nkritik bir engel söz konusu olduğunda konu satırında önceliği belirtmeniz\ndurumunda hızlıca planlama yapmaya çalışırım.\n\nAnlayışınız ve iş birliğiniz için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
      "id": 7,
      "purpose": "Akşam saatlerinde veya hafta sonlarında gönderilen acil olmayan taleplere karşı sürdürülebilir ve profesyonel iletişim düzeni önermek.",
      "title": "Mesai Dışı / Hafta Sonu Acil Olmayan İletişim Beklentisine Sınır Koyma",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Konu Adı] — Yanıt ve Çalışma Saatleri Planlaması Hakkında\n\nSayın [Unvan / Ad Soyad],\n\n[Gün / tarih ve saat]'te ilettiğiniz [kısa konu] mesajınızı mesai başlangıcında\ngördüm. Talebinizi [GG.AA.YYYY, saat/gün] itibarıyla ele alarak size güncel\ndurumu paylaşacağım.\n\nİletişimin daha düzenli ilerleyebilmesi ve hiçbir mesajın gözden kaçmaması\nadına, acil güvenlik veya kritik sistem kesintisi niteliğinde olmayan talepleri\nresmî e-posta üzerinden ve [hafta içi 09.00–17.00 / belirlenmiş mesai saatleri]\nçerçevesinde takip etmeye özen gösteriyorum. Gerçekten acil bir tarih veya\nkritik bir engel söz konusu olduğunda konu satırında önceliği belirtmeniz\ndurumunda hızlıca planlama yapmaya çalışırım.\n\nAnlayışınız ve iş birliğiniz için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nBilgi (Varsa): [Ekip üyeleri — ad.soyad@ornek.edu.tr]\nKonu: [Proje / Makale Çalışma Adı] — Katkı Paylaşımı ve Yazarlık Çerçevesi Önerisi\n\nSayın [Unvan / Ad Soyad] ve Ekip Arkadaşlarım,\n\n[Proje / Makale Çalışma Adı] çalışmasının başlangıcında iş bölümü ve çıktı\nbeklentilerinde tam şeffaflık sağlamak adına kısa bir katkı ve yazarlık\nçerçevesi oluşturmayı öneriyorum.\n\nBaşlangıç taslağı olarak şu başlıkları birlikte netleştirmemiz faydalı\nolabilir:\n1. **Görev ve katkı alanları:** [Literatür / Veri toplama / Deney / Analiz / Yazım / Gözden geçirme]\n2. **Yazarlık ve sıralama ölçütü:** Çalışmaya somut entelektüel katkı sağlayan\n   herkesin uluslararası bilimsel yayın etiği ölçütleri (ör. CRediT / ICMJE)\n   doğrultusunda yer alması ve sıralamanın dönem başı/ara kontrol noktalarında\n   yeniden gözden geçirilmesi\n3. **Veri ve kod sahipliği / arşiv:** Sürüm geçmişinin [Git / ortak kurumsal\n   klasör] üzerinde tarihli biçimde tutulması\n4. **Tez veya yan yayın kullanımı:** Çalışmadan üretilecek tez bölümleri ve\n   bildirilerin karşılıklı onay planı\n\nBu taslağı bir sonraki toplantımızda gözden geçirip son hâlini yazılı olarak\nkayda alabilirsek herkes için çok verimli olacağını düşünüyorum. Görüş ve\nönerilerinizi beklerim.\n\nSaygılarımla,\n[Ad Soyad]\nad.soyad@ornek.edu.tr",
      "id": 8,
      "purpose": "Makale, bildiri, tez veya araştırma projesi başlangıcında emek paylaşımını ve yazarlık ilkelerini ileride uyuşmazlık çıkmadan netleştirmek.",
      "title": "Proje Başında Yazarlık ve Katkı Paylaşımını Yazılı Netleştirme Teklifi",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nBilgi (Varsa): [Ekip üyeleri — ad.soyad@ornek.edu.tr]\nKonu: [Proje / Makale Çalışma Adı] — Katkı Paylaşımı ve Yazarlık Çerçevesi Önerisi\n\nSayın [Unvan / Ad Soyad] ve Ekip Arkadaşlarım,\n\n[Proje / Makale Çalışma Adı] çalışmasının başlangıcında iş bölümü ve çıktı\nbeklentilerinde tam şeffaflık sağlamak adına kısa bir katkı ve yazarlık\nçerçevesi oluşturmayı öneriyorum.\n\nBaşlangıç taslağı olarak şu başlıkları birlikte netleştirmemiz faydalı\nolabilir:\n1. **Görev ve katkı alanları:** [Literatür / Veri toplama / Deney / Analiz / Yazım / Gözden geçirme]\n2. **Yazarlık ve sıralama ölçütü:** Çalışmaya somut entelektüel katkı sağlayan\n   herkesin uluslararası bilimsel yayın etiği ölçütleri (ör. CRediT / ICMJE)\n   doğrultusunda yer alması ve sıralamanın dönem başı/ara kontrol noktalarında\n   yeniden gözden geçirilmesi\n3. **Veri ve kod sahipliği / arşiv:** Sürüm geçmişinin [Git / ortak kurumsal\n   klasör] üzerinde tarihli biçimde tutulması\n4. **Tez veya yan yayın kullanımı:** Çalışmadan üretilecek tez bölümleri ve\n   bildirilerin karşılıklı onay planı\n\nBu taslağı bir sonraki toplantımızda gözden geçirip son hâlini yazılı olarak\nkayda alabilirsek herkes için çok verimli olacağını düşünüyorum. Görüş ve\nönerilerinizi beklerim.\n\nSaygılarımla,\n[Ad Soyad]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Görev / Proje Adı] — Önceliklendirme ve Kapsam Onayı Talebi\n\nSayın [Unvan / Ad Soyad],\n\nŞu an üzerinde çalıştığım ve aynı zaman dilimine denk gelen görevler arasında\nkaynak ve takvim planlamasını doğru yapabilmem için önceliklendirme onayınıza\nihtiyaç duyuyorum:\n\n1. **Görev A:** [Kısa tanım] — İstenen teslim: [GG.AA.YYYY]\n2. **Görev B:** [Kısa tanım] — İstenen teslim: [GG.AA.YYYY]\n   *(Çelişki / eksiklik notu: [Örn. Görev B'de veri kaynağı henüz paylaşılmadı /\n   Görev A ile aynı teslim tarihine denk geliyor.])*\n\nMevcut süre içinde her iki işi de beklenen nitelikte eş zamanlı tamamlamak\nmümkün görünmemektedir. Öncelik sırasını ve varsa güncellenmiş teslim\ntarihlerini nasıl belirlememi uygun görürsünüz?\n\nÖrnek önerim:\n- Önce [Görev A] tamamlanıp [GG.AA.YYYY] tarihinde teslim edilir,\n- [Eksik bilgi/kaynak] sağlandıktan sonra [Görev B] [GG.AA.YYYY] tarihine\n  planlanır.\n\nOnayınız veya farklı yönlendirmeniz doğrultusunda hemen ilerleyebilirim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
      "id": 9,
      "purpose": "Eş zamanlı, çelişen veya yeterince tanımlanmamış taleplerde \"sorumluluk kaçırma\" algısı yaratmadan yazılı öncelik ve kapsam onayı istemek.",
      "title": "Eksik veya Çelişkili Görev Talimatında Önceliklendirme Onayı İsteme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Görev / Proje Adı] — Önceliklendirme ve Kapsam Onayı Talebi\n\nSayın [Unvan / Ad Soyad],\n\nŞu an üzerinde çalıştığım ve aynı zaman dilimine denk gelen görevler arasında\nkaynak ve takvim planlamasını doğru yapabilmem için önceliklendirme onayınıza\nihtiyaç duyuyorum:\n\n1. **Görev A:** [Kısa tanım] — İstenen teslim: [GG.AA.YYYY]\n2. **Görev B:** [Kısa tanım] — İstenen teslim: [GG.AA.YYYY]\n   *(Çelişki / eksiklik notu: [Örn. Görev B'de veri kaynağı henüz paylaşılmadı /\n   Görev A ile aynı teslim tarihine denk geliyor.])*\n\nMevcut süre içinde her iki işi de beklenen nitelikte eş zamanlı tamamlamak\nmümkün görünmemektedir. Öncelik sırasını ve varsa güncellenmiş teslim\ntarihlerini nasıl belirlememi uygun görürsünüz?\n\nÖrnek önerim:\n- Önce [Görev A] tamamlanıp [GG.AA.YYYY] tarihinde teslim edilir,\n- [Eksik bilgi/kaynak] sağlandıktan sonra [Görev B] [GG.AA.YYYY] tarihine\n  planlanır.\n\nOnayınız veya farklı yönlendirmeniz doğrultusunda hemen ilerleyebilirim.\n\nTeşekkür eder, iyi çalışmalar dilerim.\n\nSaygılarımla,\n[Ad Soyad]\n[Statü / Görev Rolü]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Laboratuvar / Cihaz / Veri Adı] Erişim Kısıtlaması ve Çalışma Süreci Hakkında\n\nSayın [Unvan / Ad Soyad],\n\n[Tez / Ders / Proje Adı] çalışmam kapsamında [GG.AA.YYYY] tarihinden itibaren\n[Laboratuvar / Cihaz / Yazılım / Veri Seti] erişimimin [durdurulduğu /\nkısıtlandığı / randevu talebimin onaylanmadığı] bilgisini aldım.\n\nAraştırma ve teslim takvimimi aksatmadan sürdürebilmem amacıyla;\n1. Söz konusu erişim kısıtlamasının gerekçesini ve varsa ilgili güvenlik veya\n   kullanım kuralını,\n2. Kısıtlamanın tahmini süresini ve erişimin yeniden açılması için benden\n   beklenen bir koşul/belge olup olmadığını,\n3. Süreç devam ederken çalışmam için kullanabileceğim alternatif bir zaman\n   dilimi veya kaynak bulunup bulunmadığını\n\nyazılı olarak paylaşabilirseniz çok memnun olurum.\n\nBilgilendirmeniz ve desteğiniz için şimdiden teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Birim / Program / Öğrenci No]\nad.soyad@ornek.edu.tr",
      "id": 10,
      "purpose": "Eğitim veya araştırma için gerekli laboratuvar, cihaz, yazılım ya da veri erişiminin kısıtlanması hâlinde yazılı gerekçe ve alternatif erişim koşulunu öğrenmek.",
      "title": "Laboratuvar veya Ekipman Erişimi Kısıtlamasında Gerekçe Sorma",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr\nKonu: [Laboratuvar / Cihaz / Veri Adı] Erişim Kısıtlaması ve Çalışma Süreci Hakkında\n\nSayın [Unvan / Ad Soyad],\n\n[Tez / Ders / Proje Adı] çalışmam kapsamında [GG.AA.YYYY] tarihinden itibaren\n[Laboratuvar / Cihaz / Yazılım / Veri Seti] erişimimin [durdurulduğu /\nkısıtlandığı / randevu talebimin onaylanmadığı] bilgisini aldım.\n\nAraştırma ve teslim takvimimi aksatmadan sürdürebilmem amacıyla;\n1. Söz konusu erişim kısıtlamasının gerekçesini ve varsa ilgili güvenlik veya\n   kullanım kuralını,\n2. Kısıtlamanın tahmini süresini ve erişimin yeniden açılması için benden\n   beklenen bir koşul/belge olup olmadığını,\n3. Süreç devam ederken çalışmam için kullanabileceğim alternatif bir zaman\n   dilimi veya kaynak bulunup bulunmadığını\n\nyazılı olarak paylaşabilirseniz çok memnun olurum.\n\nBilgilendirmeniz ve desteğiniz için şimdiden teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Birim / Program / Öğrenci No]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Kime: ad.soyad@ornek.edu.tr (Örn. Akademik Danışman / Güvenli İletişim Kişisi)\nKonu: Gizlilik Talepli Bildirim: [Kulüp / Takım Adı] Davranış Kuralı Değerlendirmesi\n\nSayın [Unvan / Ad Soyad],\n\n[Kulüp / Proje Takımı Adı] bünyesindeki çalışmalar sırasında [davranış kuralı /\ntopluluk etik ilkesi] ile örtüşmediğini düşündüğüm bir durumu, mevcut takım\nyönetimi içinde doğrudan gündeme getirmenin sağlıklı olmayacağı kanaatiyle\nsize iletmek istiyorum.\n\nKısa ve olguya dayalı özet:\n- Tarih ve ortam: [GG.AA.YYYY, toplantı / çalışma alanı / etkinlik]\n- Gözlemlenen durum: [Yorum ve kişiselleştirme olmadan somut olay/ifade özeti]\n- Süreklilik / etki: [Varsa tekrar sayısı ve proje/üyelik sürecine etkisi]\n- İlgili kayıt notu: [Varsa tarihli e-posta veya duyuru bilgisi — üçüncü kişi\n  özel verisi eklenmemiştir]\n\nBu bildirimimin ilk aşamada gizlilik ilkesi gözetilerek değerlendirilmesini ve\nmisilleme/dışlanma riski oluşturmayacak uygun bir inceleme veya yönlendirme\nyolu hakkında bilgilendirilmemi rica ederim. Konuyu uygunsanız kısa bir\ngörüşmede de aktarabilirim.\n\nDesteğiniz için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Öğrenci No / Bölüm]\nad.soyad@ornek.edu.tr",
      "id": 11,
      "purpose": "Kulüp, topluluk veya proje takımı içindeki sınır/davranış kuralı ihlalini çıkar çatışması riskini azaltmak amacıyla yönetim ekibi dışındaki akademik danışmana veya belirlenmiş güvenli iletişim kişisine bildirmek.",
      "title": "Öğrenci Kulübü / Proje Takımı Davranış Kuralı İhlalini Yönetim Dışı İletişim Kişisine Bildirme",
      "variants": [
        {
          "body": "Kime: ad.soyad@ornek.edu.tr (Örn. Akademik Danışman / Güvenli İletişim Kişisi)\nKonu: Gizlilik Talepli Bildirim: [Kulüp / Takım Adı] Davranış Kuralı Değerlendirmesi\n\nSayın [Unvan / Ad Soyad],\n\n[Kulüp / Proje Takımı Adı] bünyesindeki çalışmalar sırasında [davranış kuralı /\ntopluluk etik ilkesi] ile örtüşmediğini düşündüğüm bir durumu, mevcut takım\nyönetimi içinde doğrudan gündeme getirmenin sağlıklı olmayacağı kanaatiyle\nsize iletmek istiyorum.\n\nKısa ve olguya dayalı özet:\n- Tarih ve ortam: [GG.AA.YYYY, toplantı / çalışma alanı / etkinlik]\n- Gözlemlenen durum: [Yorum ve kişiselleştirme olmadan somut olay/ifade özeti]\n- Süreklilik / etki: [Varsa tekrar sayısı ve proje/üyelik sürecine etkisi]\n- İlgili kayıt notu: [Varsa tarihli e-posta veya duyuru bilgisi — üçüncü kişi\n  özel verisi eklenmemiştir]\n\nBu bildirimimin ilk aşamada gizlilik ilkesi gözetilerek değerlendirilmesini ve\nmisilleme/dışlanma riski oluşturmayacak uygun bir inceleme veya yönlendirme\nyolu hakkında bilgilendirilmemi rica ederim. Konuyu uygunsanız kısa bir\ngörüşmede de aktarabilirim.\n\nDesteğiniz için teşekkür ederim.\n\nSaygılarımla,\n[Ad Soyad]\n[Öğrenci No / Bölüm]\nad.soyad@ornek.edu.tr",
          "label": "Varsayılan"
        }
      ]
    },
    {
      "body": "Merhaba [İsim],\n\n[GG.AA.YYYY tarihli toplantıda / derste / son zamanlarda] yaşanan durumun\nsende nasıl hissettirdiğini merak ettim; iyi olup olmadığını sormak istedim.\nHemen uzun bir açıklama yapmak veya bir karar vermek zorunda değilsin.\n\nİstersen sadece dinlemek için buradayım. Ayrıca işine yarayabileceğini\ndüşündüğüm birkaç güvenli hatırlatma:\n- Olanları mümkünse kendi özel cihazında tarih, yer ve söylenen ifadelerle\n  kısa notlar hâlinde tutmak ileride çok yardımcı olabilir.\n- Onay vermeden kimseye bilgi aktarmayacağım; ne kadarını kiminle paylaşacağın\n  tamamen senin kararın.\n- İleride resmî bir süreç başlatmaya karar verirsen ve istersen, kendi gördüğüm\n  somut olaylarla ilgili dürüstçe tanıklık etme konusunda konuşabiliriz.\n- İstersen birlikte güvenli başvuru yollarını ve destek birimlerini\n  inceleyebiliriz.\n\nNe zaman istersen yüz yüze ya da burada sakin bir zamanda konuşabiliriz.\nYanındayım.",
      "id": 12,
      "purpose": "Zorlayıcı bir olaya tanık olunduğunda veya destek istendiğinde yargılamadan, baskı kurmadan ve mağdurun rızasını merkeze alarak güvenli dayanışma göstermek.",
      "title": "Bir Arkadaş / Tanık Olarak Mağdura Güvenli Destek ve Bilgilendirme Mesajı Gönderme",
      "variants": [
        {
          "body": "Merhaba [İsim],\n\n[GG.AA.YYYY tarihli toplantıda / derste / son zamanlarda] yaşanan durumun\nsende nasıl hissettirdiğini merak ettim; iyi olup olmadığını sormak istedim.\nHemen uzun bir açıklama yapmak veya bir karar vermek zorunda değilsin.\n\nİstersen sadece dinlemek için buradayım. Ayrıca işine yarayabileceğini\ndüşündüğüm birkaç güvenli hatırlatma:\n- Olanları mümkünse kendi özel cihazında tarih, yer ve söylenen ifadelerle\n  kısa notlar hâlinde tutmak ileride çok yardımcı olabilir.\n- Onay vermeden kimseye bilgi aktarmayacağım; ne kadarını kiminle paylaşacağın\n  tamamen senin kararın.\n- İleride resmî bir süreç başlatmaya karar verirsen ve istersen, kendi gördüğüm\n  somut olaylarla ilgili dürüstçe tanıklık etme konusunda konuşabiliriz.\n- İstersen birlikte güvenli başvuru yollarını ve destek birimlerini\n  inceleyebiliriz.\n\nNe zaman istersen yüz yüze ya da burada sakin bir zamanda konuşabiliriz.\nYanındayım.",
          "label": "Varsayılan"
        }
      ]
    }
  ],
  "meta": {
    "dilekce_sayisi": 14,
    "iletisim_sayisi": 12,
    "kaynaklar": [
      "araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/dilekce_uretici.py",
      "araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md",
      "araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_iklim_anketi_ozet.csv",
      "araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/ornek_seffaflik_raporu.json"
    ],
    "surum": "v6.1"
  },
  "ornek_iklim_csv": "yanit_id,donem,birim_kodu,q01,q02,q03,q04,q05,q06,q07,q08,q09,q10,q11,q12,q13,q14,q15,q16,q17,q18,q19,q20,q21,q22,q23,q24,q25\nK001,2025-2026-BAHAR,BIRIM_A,5,5,4,5,4,5,4,4,5,4,4,4,3,4,4,4,3,4,3,4,5,4,4,5,5\nK002,2025-2026-BAHAR,BIRIM_A,4,4,4,4,4,4,4,4,4,3,3,4,3,3,3,3,3,3,3,3,4,4,4,4,4\nK003,2025-2026-BAHAR,BIRIM_A,5,4,5,4,5,5,5,4,5,4,4,5,4,4,4,4,4,3,4,4,5,5,5,4,5\nK004,2025-2026-BAHAR,BIRIM_A,4,4,3,4,4,4,4,3,4,4,3,3,3,4,3,3,2,3,3,3,4,3,4,4,4\nK005,2025-2026-BAHAR,BIRIM_A,5,5,5,4,4,4,5,5,4,4,4,4,4,5,4,4,4,4,4,5,5,4,5,5,4\nK006,2025-2026-BAHAR,BIRIM_A,3,4,3,4,3,3,4,3,4,3,3,3,2,3,3,3,3,2,3,3,3,4,4,4,3\nK007,2025-2026-BAHAR,BIRIM_A,4,5,4,4,4,4,4,4,5,4,4,3,4,4,3,3,3,3,3,4,4,4,4,5,4\nK008,2025-2026-BAHAR,BIRIM_A,5,4,4,5,5,5,4,4,4,5,4,4,4,4,4,4,4,4,4,4,5,5,4,5,5\nK009,2025-2026-BAHAR,BIRIM_A,4,3,4,3,4,3,3,4,4,3,3,3,3,3,2,3,2,2,3,3,4,3,3,4,4\nK010,2025-2026-BAHAR,BIRIM_A,4,4,5,4,4,4,5,4,4,4,4,4,3,4,4,4,3,4,3,4,4,4,5,4,4\nK011,2025-2026-BAHAR,BIRIM_A,5,5,4,5,5,5,4,5,5,5,5,4,4,5,4,4,4,4,5,4,5,5,5,5,5\nK012,2025-2026-BAHAR,BIRIM_A,3,3,3,3,3,3,3,2,3,3,2,3,2,3,2,2,2,2,2,3,3,3,3,3,3\nK013,2025-2026-BAHAR,BIRIM_A,4,4,4,5,4,4,4,4,4,4,4,4,3,4,4,4,3,3,4,4,4,4,4,5,4\nK014,2025-2026-BAHAR,BIRIM_A,4,5,4,4,4,5,4,4,4,4,4,3,4,3,3,3,3,3,3,3,5,4,4,4,4\nK015,2025-2026-BAHAR,BIRIM_B,2,2,1,2,2,2,1,2,2,1,2,2,1,2,1,1,1,1,1,2,2,2,1,2,2\nK016,2025-2026-BAHAR,BIRIM_B,3,2,2,3,2,2,2,2,3,2,2,3,2,2,2,2,1,2,2,2,3,3,2,3,2\nK017,2025-2026-BAHAR,BIRIM_B,2,1,2,2,1,1,1,1,2,1,1,2,1,1,1,1,1,1,1,1,2,2,2,2,1\nK018,2025-2026-BAHAR,BIRIM_B,3,3,2,2,3,3,2,3,2,2,3,2,2,3,2,2,2,2,2,2,3,3,3,3,3\nK019,2025-2026-BAHAR,BIRIM_B,2,2,2,1,2,2,2,1,2,2,2,1,2,2,2,2,1,1,1,2,2,3,2,2,2\nK020,2025-2026-BAHAR,BIRIM_B,1,2,1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,2,1\nK021,2025-2026-BAHAR,BIRIM_B,3,2,3,3,2,2,2,2,3,2,3,2,2,2,3,2,2,1,2,2,3,3,2,3,3\nK022,2025-2026-BAHAR,BIRIM_B,2,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,1,2,1,2,2,2,3,2\nK023,2025-2026-BAHAR,BIRIM_B,4,3,3,3,3,3,3,2,3,3,3,3,2,3,2,2,2,2,2,3,4,3,3,3,3\nK024,2025-2026-BAHAR,BIRIM_B,2,2,2,2,1,2,1,2,2,2,2,2,1,2,2,1,1,1,1,1,2,2,2,2,2\nK025,2025-2026-BAHAR,BIRIM_B,3,2,2,2,2,2,2,1,2,2,2,2,2,1,2,2,1,1,2,2,3,2,2,2,2\nK026,2025-2026-BAHAR,BIRIM_B,2,2,2,2,2,2,2,2,1,2,2,2,2,2,1,1,1,1,1,2,3,2,2,2,2\nK027,2025-2026-BAHAR,BIRIM_C,4,4,3,4,4,4,3,4,4,3,3,4,3,3,3,3,3,2,3,3,4,4,3,4,4\nK028,2025-2026-BAHAR,BIRIM_C,3,3,3,3,3,3,3,3,3,3,3,3,2,3,2,2,2,2,2,3,3,3,3,3,3\nK029,2025-2026-BAHAR,BIRIM_C,4,5,4,4,4,4,4,4,4,4,4,4,4,4,3,4,3,3,4,4,4,4,4,5,4\nK030,2025-2026-BAHAR,BIRIM_C,3,3,2,3,3,3,2,3,3,2,2,3,2,2,2,2,2,1,2,2,3,3,3,3,2\nK031,2025-2026-BAHAR,BIRIM_C,4,4,4,3,4,4,4,3,4,4,3,4,3,3,4,3,3,3,3,3,4,4,4,4,4\nK032,2025-2026-BAHAR,BIRIM_C,3,4,3,3,3,3,3,3,4,3,3,3,3,3,3,3,2,3,2,3,4,3,3,4,3\nK033,2025-2026-BAHAR,BIRIM_C,4,3,4,4,3,4,3,3,3,3,3,3,3,3,3,3,3,2,3,3,4,3,4,4,3\n",
  "ornek_seffaflik_json": {
    "basvuru_ozeti": {
      "acik_dosya": 7,
      "kapsam_disi_kapanan": 5,
      "onleyici_kanal_cozulen": 87,
      "resmi_kurula_yonlendirilen": 29,
      "toplam_basvuru": 128
    },
    "birim_x_kanal_matrisi": {
      "aciklama": "Kurgusal 2x2 birim grubu x kanal alt tablosu: BIRIM_GRUP_B / resmi_yonlendirme hücresi n < 10 nedeniyle SUPPRESSED_K10 olarak bastırılmıştır. 2x2 tabloda satır ve sütun toplamları açıkken tek bir iç hücrenin dahi gösterilmesi gizli hücreyi kesin olarak çözdürdüğünden, diğer üç iç hücre SUPPRESSED_SECONDARY olarak tamamlayıcı bastırmaya alınmıştır.",
      "genel_toplam": 60,
      "satirlar": [
        {
          "birim_grubu_kodu": "BIRIM_GRUP_A",
          "onleyici_kanal": "SUPPRESSED_SECONDARY",
          "resmi_yonlendirme": "SUPPRESSED_SECONDARY",
          "satir_toplam": 38
        },
        {
          "birim_grubu_kodu": "BIRIM_GRUP_B",
          "onleyici_kanal": "SUPPRESSED_SECONDARY",
          "resmi_yonlendirme": "SUPPRESSED_K10",
          "satir_toplam": 22
        }
      ],
      "sutun_toplamlari": {
        "onleyici_kanal": 37,
        "resmi_yonlendirme": 23
      }
    },
    "duzeltici_aksiyonlar": [
      {
        "aksiyon_kodu": "AKS_01",
        "durum": "devam_ediyor",
        "hedef_donem": "2026-Q4",
        "ozet": "Tüm akademik birimlerde dönem başı açık değerlendirme rubriği ve yazılı görev tanımı paylaşım oranının izlenmesi.",
        "sorumlu_rol": "Karma Denetim Kurulu"
      },
      {
        "aksiyon_kodu": "AKS_02",
        "durum": "planlandi",
        "hedef_donem": "2027-Q1",
        "ozet": "Misilleme kontrol takibi (60 ve 180. gün) hatırlatmalarının otomatikleştirilmesi ve P90 ön değerlendirme süresinin 7 iş gününün altına indirilmesi.",
        "sorumlu_rol": "Bağımsız Kampüs Ombudsmanlık Ofisi"
      }
    ],
    "eksen_dagilimi": [
      {
        "acik_dosya": 3,
        "eksen_adi": "Akademisyen -> Öğrenci (Lisans ve Lisansüstü)",
        "eksen_kodu": "OA",
        "kapsam_disi_kapanan": 2,
        "onleyici_kanal_cozulen": 36,
        "resmi_kurula_yonlendirilen": 11,
        "toplam_basvuru": 52
      },
      {
        "acik_dosya": 2,
        "eksen_adi": "Akademisyen <-> Akademisyen (Dikey ve Yatay)",
        "eksen_kodu": "AA",
        "kapsam_disi_kapanan": 1,
        "onleyici_kanal_cozulen": 19,
        "resmi_kurula_yonlendirilen": 9,
        "toplam_basvuru": 31
      },
      {
        "acik_dosya": 1,
        "eksen_adi": "Öğrenci <-> Öğrenci ve Dijital Ortamlar",
        "eksen_kodu": "AD",
        "kapsam_disi_kapanan": 1,
        "onleyici_kanal_cozulen": 20,
        "resmi_kurula_yonlendirilen": 4,
        "toplam_basvuru": 26
      },
      {
        "acik_dosya": 1,
        "eksen_adi": "İdari Süreçler ve Kurumsal Yapı",
        "eksen_kodu": "ID",
        "kapsam_disi_kapanan": 1,
        "onleyici_kanal_cozulen": 12,
        "resmi_kurula_yonlendirilen": 5,
        "toplam_basvuru": 19
      }
    ],
    "gizlilik_politikasi": {
      "aciklama": "Bu rapor tamamen kurgusal örnek verilerden oluşmaktadır. Hiçbir gerçek kişi, birim veya kurum verisi içermez. 10'un altındaki hücreler SUPPRESSED_K10 ile birincil olarak, satır/sütun toplamlarından geri hesaplamayı önlemek için eşleşen hücreler SUPPRESSED_SECONDARY ile ikincil olarak bastırılmıştır.",
      "asgari_esik_k": 10,
      "birincil_bastirma_kodu": "SUPPRESSED_K10",
      "ikincil_bastirma_kodu": "SUPPRESSED_SECONDARY",
      "ikincil_bastirma_uygulandi": true
    },
    "iklim_anketi_ozeti": {
      "anket_donemi": "2025-2026-BAHAR",
      "bastirilan_birim_sayisi": 1,
      "boyutlar": [
        {
          "bottom_2_box_yuzde": 27.9,
          "boyut_adi": "Değerlendirme ve Karar Şeffaflığı",
          "boyut_kodu": "A",
          "cronbach_alfa": 0.964,
          "iqr": 1.8,
          "medyan": 3.4,
          "ortalama": 3.26,
          "risk_duzeyi": "Orta / İzleme"
        },
        {
          "bottom_2_box_yuzde": 33.3,
          "boyut_adi": "İletişim Kültürü ve Saygı",
          "boyut_kodu": "B",
          "cronbach_alfa": 0.968,
          "iqr": 1.8,
          "medyan": 3.2,
          "ortalama": 3.11,
          "risk_duzeyi": "Orta / İzleme"
        },
        {
          "bottom_2_box_yuzde": 38.2,
          "boyut_adi": "Görev, Yük ve Emek Adaleti",
          "boyut_kodu": "C",
          "cronbach_alfa": 0.959,
          "iqr": 1.4,
          "medyan": 2.8,
          "ortalama": 2.83,
          "risk_duzeyi": "Yüksek risk"
        },
        {
          "bottom_2_box_yuzde": 48.5,
          "boyut_adi": "Denetim, Güvenlik ve Başvuru Kanalları",
          "boyut_kodu": "D",
          "cronbach_alfa": 0.974,
          "iqr": 1.4,
          "medyan": 2.6,
          "ortalama": 2.52,
          "risk_duzeyi": "Yüksek risk"
        },
        {
          "bottom_2_box_yuzde": 24.2,
          "boyut_adi": "Akran İklimi ve Dijital Ortam",
          "boyut_kodu": "E",
          "cronbach_alfa": 0.969,
          "iqr": 1.6,
          "medyan": 3.6,
          "ortalama": 3.36,
          "risk_duzeyi": "Orta / İzleme"
        }
      ],
      "genel_indeks_ortalama": 3.01,
      "guven_maddesi_q17_ortalama": 2.3,
      "ikincil_bastirilan_birim_sayisi": 1,
      "katilimci_sayisi": 33
    },
    "kurum_kodu": "KURUM_ORNEK_01",
    "misilleme_ve_guvenlik": {
      "gizlilik_ihlali_sayisi": 0,
      "izleme_180_gun_tamamlanan": 54,
      "izleme_60_gun_tamamlanan": 79,
      "misilleme_bildirimi_sayisi": "SUPPRESSED_K10"
    },
    "rapor_donemi": {
      "akademik_yil": "2025-2026",
      "baslangic_tarihi": "2025-09-01",
      "bitis_tarihi": "2026-08-31",
      "yayim_tarihi": "2026-10-15"
    },
    "rapor_id": "ORNEK_RAPOR_2025_2026",
    "sema_surumu": "1.0.0",
    "sla_metrikleri": {
      "arabuluculuk_kapanis_is_gunu": {
        "hedef_is_gunu": 20,
        "iqr": 7.5,
        "medyan": 16.0,
        "orneklem_sayisi": 87,
        "ortalama": 17.2,
        "p90": 24.0
      },
      "ilk_alindi_bildirimi_is_gunu": {
        "hedef_is_gunu": 2,
        "iqr": 1.0,
        "medyan": 1.5,
        "orneklem_sayisi": 128,
        "ortalama": 1.7,
        "p90": 2.5
      },
      "on_degerlendirme_is_gunu": {
        "hedef_is_gunu": 7,
        "iqr": 3.0,
        "medyan": 5.5,
        "orneklem_sayisi": 123,
        "ortalama": 6.1,
        "p90": 8.5
      }
    },
    "veri_turu": "kurgusal-ornek",
    "yapisal_kok_nedenler": [
      {
        "baslik": "Suskunluk sarmalı ve misilleme kaygısı",
        "gozlem_ozeti": "Örnek anket verisinde gizlilik ve başvuru güveni boyutundaki (Boyut D) düşük ortalama ve yüksek Bottom-2-Box oranı, şikâyet kanallarına güvenin öncelikli iyileştirme alanı olduğunu göstermektedir.",
        "iliskili_eksenler": [
          "OA",
          "AA",
          "ID"
        ],
        "kod": "R1"
      },
      {
        "baslik": "Değerlendirme ve görev dağılımında rubrik eksikliği",
        "gozlem_ozeti": "Kurgusal başvuru özetinde OA ve AA eksenlerindeki dosyaların önemli bölümü yazılı olmayan görev ve performans beklentilerinden kaynaklanan uyuşmazlık örüntüleri yansıtmaktadır.",
        "iliskili_eksenler": [
          "OA",
          "AA"
        ],
        "kod": "R3"
      }
    ]
  }
};
