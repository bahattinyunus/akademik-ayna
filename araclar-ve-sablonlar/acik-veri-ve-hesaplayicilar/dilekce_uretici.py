#!/usr/bin/env python3
"""
akademik-ayna — %100 Yerel Dilekçe Taslağı Üretici CLI Aracı (MIT Lisansı).

Copyright (c) 2026 Bahattin Yunus Çetin ve akademik-ayna katkıcıları

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

Sıfır dış bağımlılıklı (yalnızca Python 3.10+ standart kütüphanesi),
%100 yerel çalışan dilekçe taslağı üretici. Hiçbir ağ çağrısı, telemetri
veya dış veri aktarımı yapmaz.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DISCLAIMER_HEADER = """================================================================================
HUKUKİ SORUMLULUK REDDİ VE EBYS KAYIT HATIRLATMASI
--------------------------------------------------------------------------------
1. Bu metin yalnızca genel yapısal bir taslaktır; hukuki danışmanlık yerine
   geçmez. Başvuru öncesinde üniversitenizin ilgili yönetmeliğini, yetkili
   birimini ve güncel mevzuat/dava açma sürelerini mutlaka kontrol edin.
2. Dilekçenizi mutlaka tarih ve EVRAK KAYIT / EBYS NUMARASI alarak teslim edin
   ve imzalı/onaylı bir kopyasını saklayın.
3. Gizlilik Notu: Bu araç %100 yerel çalışır; ağ bağlantısı veya telemetri
   kullanmaz. Gerçek kişisel verilerinizi doldurduğunuz dosyaları herkese açık
   depo veya platformlara yüklemeyin.
================================================================================"""


@dataclass(frozen=True)
class FieldSpec:
    key: str
    label: str
    sample: str
    hint: str = ""


@dataclass(frozen=True)
class TemplateSpec:
    id: int
    title: str
    legislation: str
    deadline_note: str
    specific_note: str
    fields: tuple[FieldSpec, ...]
    body: str


TEMPLATES: tuple[TemplateSpec, ...] = (
    TemplateSpec(
        id=1,
        title="Sınav / Değerlendirme Gerekçesi ve Yeniden İnceleme",
        legislation="İlgili Üniversite Eğitim-Öğretim ve Sınav Yönetmeliği",
        deadline_note="İlan tarihinden itibaren yönetmelikteki itiraz süresini kontrol edin (çoğu kurumda 3–7 iş günü).",
        specific_note="Maddi hata incelemesi ile akademik takdir itirazı ayrımını gözetin; rubrik veya teslim zaman damgası ekleyin.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("birim_adi", "Fakülte / Yüksekokul / Bölüm Başkanlığı", "[Fakülte / Yüksekokul / Bölüm Başkanlığı]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("program_adi", "Bölüm / Program Adı", "[Bölüm / Program Adı]"),
            FieldSpec("sinif", "Sınıf", "[Sınıf]"),
            FieldSpec("ogrenci_no", "Öğrenci No", "[Öğrenci No]"),
            FieldSpec("donem", "Akademik Yıl / Dönem", "[Akademik Yıl / Dönem]"),
            FieldSpec("ders", "Ders Kodu ve Adı", "[Ders Kodu - Ders Adı]"),
            FieldSpec("degerlendirme_turu", "Değerlendirme Türü", "[Vize / Final / Proje / Sözlü]"),
            FieldSpec("ilan_notu", "İlan Edilen Not", "[Not]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ekler", "Ekler", "[Varsa teslim/yükleme zaman damgası veya ilan edilen rubrik kopyası]"),
        ),
        body="""T.C.
{universite_adi}
{birim_adi}'na

Konu: Sınav / Değerlendirme Sonucunun Gerekçeli İncelenmesi Talebi

{tarih}

{program_adi} programı {sinif} sınıf {ogrenci_no} numaralı öğrencisiyim.
{donem} döneminde aldığım {ders} dersinin {degerlendirme_turu} değerlendirmesine
ilişkin ilan edilen notum {ilan_notu} olarak görünmektedir.

İlgili değerlendirmeye ait cevap kâğıdımın / çalışmamın maddi hata yönünden ve
ilan edilmiş değerlendirme ölçütleri (rubrik) çerçevesinde yeniden incelenmesini,
sonucun tarafıma yazılı ve gerekçeli olarak bildirilmesini arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci No: {ogrenci_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ekler}""",
    ),
    TemplateSpec(
        id=2,
        title="Lisansüstü Danışman Değişikliği",
        legislation="Üniversite Lisansüstü Eğitim ve Öğretim Yönetmeliği",
        deadline_note="Azami öğrenim ve tez önerisi/savunma takvimini etkilemeden önce başvuru yapın.",
        specific_note="Üretilen özgün veri, kod ve tez taslaklarının korunması ile akademik hakların devri konusunu yazılılaştırın.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("enstitu_adi", "Enstitü Adı", "[Enstitü Adı]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("program_adi", "Anabilim Dalı / Program Adı", "[Anabilim Dalı / Program Adı]"),
            FieldSpec("program_duzeyi", "Program Düzeyi", "[Tezli Yüksek Lisans / Doktora]"),
            FieldSpec("ogrenci_no", "Öğrenci No", "[Öğrenci No]"),
            FieldSpec("donem", "Başlangıç Dönemi", "[Dönem]"),
            FieldSpec("mevcut_danisman", "Mevcut Danışman (Unvan / Rol)", "[Unvan / Rol]"),
            FieldSpec("gerekce", "Değişiklik Gerekçesi", "[Akademik çalışma yönelimi değişikliği / araştırma sürecindeki uyum sorunu]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Varsa önerilen yeni danışman kabul formu / güncel tez ilerleme özeti]"),
            FieldSpec("ek_2", "Ek 2", "[Varsa önceki danışmanla yapılmış tarihli yazışma özetleri]"),
        ),
        body="""T.C.
{universite_adi}
{enstitu_adi} Müdürlüğü'ne

Konu: Tez Danışmanı Değişikliği Talebi

{tarih}

Enstitünüz {program_adi} {program_duzeyi} programı {ogrenci_no} numaralı
öğrencisiyim. {donem} itibarıyla mevcut danışmanım {mevcut_danisman} ile tez
sürecimi sürdürmekteyim.

{gerekce} nedeniyle tez çalışmamı sağlıklı ve zamanında sürdürebilmek amacıyla
danışman değişikliği yapılmasına ihtiyaç doğmuştur.

Üniversitemiz Lisansüstü Eğitim ve Öğretim Yönetmeliği'nin ilgili hükümleri
çerçevesinde danışman değişikliği talebimin değerlendirilmesini, mevcut tez
aşamasında ürettiğim özgün çalışmaların ve akademik haklarımın gözetilmesini
ve sonucun tarafıma yazılı olarak bildirilmesini arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci No: {ogrenci_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=3,
        title="Kurum İçi Mobbing İnceleme Başvurusu",
        legislation="2025/3 s. Cumhurbaşkanlığı Genelgesi, 2547 / 657 / 4857 ve TBK m. 417",
        deadline_note="İdari başvuru yanıt süresi kural olarak 30 gündür; dış kanallara (KDK/TİHEK) geçişte bu tarih ve EBYS no esastır.",
        specific_note="Yorum ve sıfatlar yerine tarih, yer, kanal, somut işlem ve belge referansı içeren kronolojik örüntü sunun.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("yetkili_birim", "Muhatap Birim", "[Rektörlük / Psikolojik Tacizle Mücadele Birimi / Etik Kurul]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Görev / Öğrenim Birimi", "[Birim / Fakülte / Bölüm Adı]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"),
            FieldSpec("baslangic_tarihi", "Başlangıç Tarihi", "[Başlangıç Tarihi]"),
            FieldSpec("olay_1", "Olay 1 (Tarih - Yer/Kanal - Somut Olay)", "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"),
            FieldSpec("olay_2", "Olay 2 (Tarih - Yer/Kanal - Somut Olay)", "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"),
            FieldSpec("olay_3", "Olay 3 (Tarih - Yer/Kanal - Somut Olay)", "[GG.AA.YYYY - Yer/Kanal]: [Yorumsuz somut olay ve varsa tanık/belge referansı]"),
            FieldSpec("statu_mevzuat", "Statüye Göre İlgili Kanun", "[2547 / 657 / 4857 ve TBK m. 417]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_2", "Ek 2", "[Varsa resmi e-posta çıktıları, önceki başvuru kayıt numaraları]"),
        ),
        body="""T.C.
{universite_adi}
{yetkili_birim}'a

Konu: Tekrarlayan Olumsuz Tutum ve Uygulamalara İlişkin İdari İnceleme Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu} olarak görev yapmaktayım / öğrenim
görmekteyim.

{baslangic_tarihi} tarihinden bu yana süregelen ve aşağıda kronolojik olarak
özetlenen somut olaylar, eğitim/çalışma sürecimi olumsuz etkilemekte ve
sistematik bir yıldırma örüntüsü oluşturmaktadır:

1. {olay_1}
2. {olay_2}
3. {olay_3}

6 Mart 2025 tarihli 2025/3 sayılı Cumhurbaşkanlığı Genelgesi, {statu_mevzuat}
ve ilgili mevzuat çerçevesinde; gizlilik ve kişisel verilerin korunması ilkeleri
gözetilerek gerekli idari incelemenin başlatılmasını, süreç boyunca olası
misillemelere karşı koruyucu tedbirlerin değerlendirilmesini ve sonucun tarafıma
yazılı olarak bildirilmesini arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. Kronolojik olay özeti
2. {ek_2}""",
    ),
    TemplateSpec(
        id=4,
        title="4982 Bilgi Edinme ve Evrak Akıbeti Sorgulama",
        legislation="4982 Sayılı Bilgi Edinme Hakkı Kanunu",
        deadline_note="İdare başvuruyu 15 iş günü içinde (başka kurum/birim bilgisi gerektirirse 30 iş günü) yanıtlamakla yükümlüdür.",
        specific_note="Önceki dilekçenin tarih ve EBYS kayıt numarasını mutlaka belirtin; ret hâlinde BEDK itiraz süresi 15 gündür.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Rektörlük / Bilgi Edinme Birimi]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("onceki_tarih", "Önceki Başvuru Tarihi", "[GG.AA.YYYY]"),
            FieldSpec("onceki_birim", "Önceki Başvuru Birimi", "[İlgili Birim]"),
            FieldSpec("ebys_no", "Önceki Evrak Kayıt / EBYS Sayı No", "[Evrak Kayıt / EBYS Sayı No]"),
            FieldSpec("talep_konusu", "Önceki Talep Konusu", "[kısa talep konusu]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Evrak kayıt numaralı önceki dilekçe kopyası]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'ne

Konu: 4982 Sayılı Bilgi Edinme Hakkı Kanunu Kapsamında Başvuru Akıbeti Talebi

{tarih}

{onceki_tarih} tarihinde {onceki_birim}'e sunduğum {ebys_no} sayılı dilekçem ile
{talep_konusu} hakkında başvuruda bulundum. Ancak aradan geçen süre zarfında
tarafıma yazılı bir yanıt ulaşmamıştır.

4982 sayılı Bilgi Edinme Hakkı Kanunu kapsamında;
1. Söz konusu başvurunun hangi birimde ve hangi aşamada olduğunun,
2. Başvuru hakkında herhangi bir karar veya işlem tesis edilip edilmediğinin,
3. Edildi ise karar tarih ve sayısının

yasal süresi içinde tarafıma yazılı olarak bildirilmesini arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}""",
    ),
    TemplateSpec(
        id=5,
        title="KDK Başvurusu (6328 Sayılı Kanun)",
        legislation="6328 Sayılı Kamu Denetçiliği Kurumu Kanunu",
        deadline_note="Kurum içi başvuru (veya zımni ret) sonrası 6 ay içinde başvurun; derdest yargı uyuşmazlığı incelenmez (m. 17/3).",
        specific_note="Yalnızca kamu idaresi niteliğindeki devlet üniversitelerini kapsar; vakıf üniversiteleri kapsam dışıdır.",
        fields=(
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("tckn", "T.C. Kimlik No", "[Yalnızca resmî başvuru sırasında doldurulur]"),
            FieldSpec("statu", "Statü / Görev", "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"),
            FieldSpec("eposta", "İletişim E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("tebligat_adresi", "Tebligat Adresi", "[Açık Tebligat Adresi]"),
            FieldSpec("idare_adi", "Şikâyet Edilen İdare", "[Devlet Üniversitesi Adı / Rektörlüğü]"),
            FieldSpec("konu", "Başvuru Konusu", "[İşlem / eylem / idari ihmal / yetersiz ön inceleme]"),
            FieldSpec("kronoloji_1", "Kronoloji 1", "[GG.AA.YYYY]: [Olayın/işlemin yorumsuz özeti ve ilgili belge/EBYS referansı]"),
            FieldSpec("kronoloji_2", "Kronoloji 2", "[GG.AA.YYYY]: [Tekrarlayan olumsuz tutum veya idari ihmal — somut dayanak]"),
            FieldSpec("kronoloji_3", "Kronoloji 3", "[GG.AA.YYYY]: [Kuruma yapılan yazılı başvurunun tarih ve EBYS sayı numarası]"),
            FieldSpec("kronoloji_4", "Kronoloji 4", "[GG.AA.YYYY]: [Kurumun verdiği ret/eksik cevap tarihi veya zımni ret tarihi]"),
            FieldSpec("ihlaledilen_ilkeler", "İhlal Edilen İyi Yönetim İlkeleri", "[şeffaflık / tarafsızlık / hesap verilebilirlik / makul sürede karar verme]"),
            FieldSpec("somut_talep", "Somut Talep", "[Şikâyet dosyasının tarafsız yeniden değerlendirilmesi / usul hatasının düzeltilmesi]"),
            FieldSpec("tarih", "Tarih", "[GG.AA.YYYY]"),
            FieldSpec("ek_4", "Ek 4", "[Varsa ilgili kurul kararları, resmî e-postalar, görev/takvim belgeleri]"),
        ),
        body="""T.C.
KAMU DENETÇİLİĞİ KURUMU BAŞKANLIĞI'NA
(e-Başvuru: ombudsman.gov.tr veya fiziki teslim)

Şikâyetçi Bilgileri:
Ad Soyad: {ad_soyad}
T.C. Kimlik No: {tckn}
Statü / Görev: {statu}
İletişim E-posta: {eposta}
İletişim / Tebligat Adresi: {tebligat_adresi}

Şikâyet Edilen İdare: {idare_adi}
Konu: {konu} hakkında inceleme ve tavsiye kararı verilmesi talebi.

Başvuru Özeti ve Kronoloji:
1. {kronoloji_1}
2. {kronoloji_2}
3. {kronoloji_3}
4. {kronoloji_4}

İyi Yönetim İlkeleri ve Hukuki Değerlendirme:
Yukarıda özetlenen süreçte {ihlaledilen_ilkeler} ilkelerine aykırı hareket
edildiği değerlendirilmektedir. İlgili uyuşmazlık hâlen herhangi bir yargı
merciinde derdest değildir. *(Telafisi güç/imkânsız zarar nedeniyle doğrudan
başvuruluyorsa bu gerekçe ayrıca açıkça yazılmalıdır.)*

Talep (Net ve Ölçülebilir):
6328 sayılı Kamu Denetçiliği Kurumu Kanunu kapsamında başvurumun incelenerek;
1. {somut_talep},
2. İlgili idareye bu yönde TAVSİYE KARARI verilmesi

hususunda gereğini arz ederim.

Tarih: {tarih}
Ad Soyad: {ad_soyad}
İmza:

Ekler:
1. Kronolojik olay ve yazışma özeti
2. Kurum içi başvuru dilekçesi ve EBYS kayıt numarası kopyası
3. Kurumun yazılı yanıtı (varsa) ve tebliğ tarihini gösterir belge
4. {ek_4}""",
    ),
    TemplateSpec(
        id=6,
        title="TİHEK Ayrımcılık Temelli Yıldırma Başvurusu (6701 Sayılı Kanun)",
        legislation="6701 Sayılı TİHEK Kanunu (m. 2, 3, 17, 21 ve 25)",
        deadline_note="Muhataba ön başvuru sonrası 30 gün beklenmelidir (telafisi güç zarar hariç); normal e-posta/faks başvurularında asıl dilekçe 15 gün içinde ulaştırılır.",
        specific_note="Devlet ve vakıf üniversitelerini kapsar. 6701 m. 3'teki 15 ayrımcılık temelinden en az biriyle somut illiyet bağı kurulmalıdır.",
        fields=(
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("tckn", "T.C. Kimlik No", "[Yalnızca resmî başvuru sırasında doldurulur]"),
            FieldSpec("statu", "Kurumdaki Statü", "[Akademik / İdari Personel / Araştırma Görevlisi / Öğrenci / Bursiyer]"),
            FieldSpec("eposta", "İletişim E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("tebligat_adresi", "Tebligat Adresi", "[Açık Tebligat Adresi]"),
            FieldSpec("muhatap", "Muhatap Kurum / Kişi", "[Devlet veya Vakıf Üniversitesi Adı / İlgili Birim]"),
            FieldSpec("ayrimcilik_temeli", "Ayrımcılık Temeli (6701 m. 3)", "[cinsiyet / sağlık durumu / engellilik / felsefi ve siyasi görüş / yaş vb.]"),
            FieldSpec("basvuru_turu", "Başvuru Türü", "[İşyerinde yıldırma / doğrudan ayrımcılık / makul düzenleme yapmama]"),
            FieldSpec("on_basvuru_kaydi", "Ön Başvuru Tarihi ve EBYS No", "[GG.AA.YYYY / Sayı No]"),
            FieldSpec("on_basvuru_sonuc", "30 Günlük Süre Sonu / Verilen Cevap", "[Tarih ve ret/cevapsızlık özeti]"),
            FieldSpec("emare_1", "Emare 1", "[GG.AA.YYYY — Yer/Kanal]: [Somut işlem/olay ve emsal kişilere kıyasla farklı muamele]"),
            FieldSpec("emare_2", "Emare 2", "[GG.AA.YYYY — Yer/Kanal]: [Nesnel belgeye/rapora rağmen sürdürülen uygulama]"),
            FieldSpec("emare_3", "Emare 3", "[GG.AA.YYYY — Yer/Kanal]: [Sürekliliği gösteren diğer tarihli belge/yazışma]"),
            FieldSpec("tarih", "Tarih", "[GG.AA.YYYY]"),
            FieldSpec("ek_3", "Ek 3", "[Kuvvetli emare belgeleri: görevlendirme yazıları, emsal kıyas verisi, raporlar]"),
        ),
        body="""T.C.
TÜRKİYE İNSAN HAKLARI VE EŞİTLİK KURUMU BAŞKANLIĞI'NA
(e-Başvuru / KEP: tihek.gov.tr veya fiziki teslim)

Başvuran Bilgileri:
Ad Soyad: {ad_soyad}
T.C. Kimlik No: {tckn}
Kurumdaki Statü: {statu}
İletişim E-posta: {eposta}
Tebligat Adresi: {tebligat_adresi}

Muhatap Kurum / Kişi: {muhatap}
İlişkilendirilen Ayrımcılık Temeli (6701 m. 3): {ayrimcilik_temeli}
Başvuru Türü: {basvuru_turu}

1. Muhataba Ön Başvuru Bilgisi (6701 m. 17/2):
- Ön başvuru tarihi ve EBYS/kayıt no: {on_basvuru_kaydi}
- 30 günlük süre sonu / verilen cevap: {on_basvuru_sonuc}
  *(Telafisi güç zarar istisnasına dayanılıyorsa somut gerekçesi yazılmalıdır.)*

2. Olayların Kronolojisi ve İlliyet Bağı (Kuvvetli Emare / Karine):
Aşağıdaki tekrarlayan eylemlerin yukarıda belirtilen ayrımcılık temeliyle
bağlantılı olduğunu ve kişiyi dışlama / soğutma / bıktırma etkisi doğurduğunu
gösteren somut olgular:
1. {emare_1}
2. {emare_2}
3. {emare_3}

3. Talep:
6701 sayılı Kanun'un 2, 3, 17, 21 ve 25. maddeleri kapsamında;
1. Sunulan kuvvetli emareler ışığında ispat yükünün muhataba geçirilerek
   ayrımcılık yasağı ve işyerinde yıldırma iddiamın incelenmesini,
2. İhlalin tespiti hâlinde gerekli idari yaptırımın uygulanmasını ve ayrımcı
   uygulamaların sonlandırılması yönünde karar verilmesini

arz ederim.

Tarih: {tarih}
Ad Soyad: {ad_soyad}
İmza:

Ekler:
1. Muhataba yapılan ön başvuru dilekçesi, kayıt numarası ve varsa cevabı
2. Kronolojik olay çizelgesi
3. {ek_3}""",
    ),
    TemplateSpec(
        id=7,
        title="Bilimsel Araştırma ve Yayın Etiği Kurulu (2547 m. 53/A)",
        legislation="2547 Sayılı Kanun m. 53/A ve YÖK Bilimsel Araştırma ve Yayın Etiği Yönergesi",
        deadline_note="Disiplin zamanaşımı ve yayın düzeltme/geri çekme süreçlerini kaçırmamak için delil toplandığında gecikmeden başvurun.",
        specific_note="Sürüm geçmişi, ham veri zaman damgaları ve resmî yazışma zinciri belirleyicidir; üçüncü kişi verilerini KVKK yönünden koruyun.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("etik_kurul", "İlgili Etik Kurul", "[İlgili Bilimsel Araştırma ve Yayın Etiği Kurulu]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Fakülte / Enstitü / Bölüm Adı", "[Fakülte / Enstitü / Bölüm Adı]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / Bursiyer]"),
            FieldSpec("calisma_adi", "Çalışma / Proje Adı", "[Proje / Makale / Bildiri / Tez Çalışması Adı]"),
            FieldSpec("yayin_yeri", "Yayın / Gönderim Yeri ve Tarihi", "[Dergi / Konferans / Sistem Adı, GG.AA.YYYY]"),
            FieldSpec("doi_isbn", "DOI / ISBN / Başvuru No (varsa)", "[Numara]"),
            FieldSpec("iddia_turu", "İddia Türü", "[Yazar adının haksız çıkarılması / katkısı olmayan kişinin eklenmesi / izinsiz kullanım]"),
            FieldSpec("katki_1", "Katkı / Kronoloji 1", "[GG.AA.YYYY]: [Araştırma tasarımı, deney, veri, analiz, kod veya yazım katkısı]"),
            FieldSpec("katki_2", "Katkı / Kronoloji 2", "[GG.AA.YYYY]: [Taslak gönderimi, sürüm/Git kaydı veya hakem süreci e-postası]"),
            FieldSpec("katki_3", "Katkı / Kronoloji 3", "[GG.AA.YYYY]: [Yazar listesinde tespit edilen değişiklik ve netleştirme e-postası]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_3", "Ek 3", "[Varsa yazarlık mutabakatına ve katkı paylaşımına dair e-posta çıktıları]"),
            FieldSpec("ek_4", "Ek 4", "[Varsa daha önce kuruma veya dergi editörlüğüne yapılan başvuru kayıtları]"),
        ),
        body="""T.C.
{universite_adi} Rektörlüğü'ne
({etik_kurul}'na sunulmak üzere)

Konu: Bilimsel Araştırma ve Yayın Etiği İhlali İddiası (Haksız Yazarlık /
      Emek Katkısının Çıkarılması veya İzinsiz Kullanım) Hakkında Ön İnceleme Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu} olarak çalışmaktayım / öğrenim
görmekteyim.

{calisma_adi} başlıklı çalışmada aşağıda künye ve katkı dökümü sunulan
bilimsel araştırma ve yayın etiği ihlali şüphesinin değerlendirilmesi amacıyla
başvurmaktayım:

1. İlgili Yayın / Çalışma Künyesi:
- Başlık: {calisma_adi}
- Yayın / Gönderim Yeri ve Tarihi: {yayin_yeri}
- DOI / ISBN / Başvuru No (varsa): {doi_isbn}
- İddia Türü: {iddia_turu}

2. Somut Katkı ve Zaman Damgalı Kronoloji:
- {katki_1}
- {katki_2}
- {katki_3}

3. Hukuki ve Usuli Talep:
2547 sayılı Yükseköğretim Kanunu'nun 53/A maddesi ve Yükseköğretim Kurumları
Bilimsel Araştırma ve Yayın Etiği Yönergesi kapsamında;
1. İddiamın yetkili Bilimsel Araştırma ve Yayın Etiği Kurulu tarafından
   gizlilik ilkesi gözetilerek ön incelemeye alınmasını,
2. Çalışmaya ilişkin ham veri, sürüm geçmişi ve katkı kayıtlarının delil olarak
   korunması için gerekli tedbirlerin gözetilmesini,
3. İnceleme sonucuna göre gerekli idari ve etik sürecin başlatılarak sonucun
   tarafıma yazılı olarak bildirilmesini

arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. İlgili çalışma / yayın kopyası ve künye bilgisi
2. Kronolojik katkı tablosu (tarihli taslak sürümleri / Git veya bulut zaman damgaları / ham veri dizini)
3. {ek_3}
4. {ek_4}""",
    ),
    TemplateSpec(
        id=8,
        title="CİMER / YÖK Yapılandırılmış İdari Başvuru",
        legislation="3071 s. Dilekçe Hakkı Kanunu, 4982 s. Kanun, 2547 s. Kanun ve 2025/3 Genelgesi",
        deadline_note="Mümkünse önce kurum içi EBYS başvurusu yapın; CİMER/YÖK başvurusu İYUK dava açma süresini tek başına durdurmayabilir.",
        specific_note="Metin ilgili üniversiteye iletilebileceğinden gereksiz kişisel yorum ve üçüncü kişi verisi eklemeyin.",
        fields=(
            FieldSpec("kanal", "Başvuru Kanalı", "[CİMER (cimer.gov.tr) / YÖK (yok.gov.tr)]"),
            FieldSpec("universite_adi", "Üniversite Adı", "[Devlet / Vakıf] [Üniversite Adı]"),
            FieldSpec("birim_adi", "Fakülte / Enstitü / Bölüm", "[Fakülte / Enstitü / Bölüm]"),
            FieldSpec("kisa_konu", "Kısa Konu", "[Yanıtsız Dilekçe / Usulsüz Değerlendirme / Tekrarlayan Olumsuz Uygulama]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Akademik Personel / İdari Personel / Bursiyer]"),
            FieldSpec("eposta", "İletişim E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("onceki_tarih_birim", "Önceki Başvuru Tarih ve Birim", "[GG.AA.YYYY — İlgili Birim / Rektörlük]"),
            FieldSpec("ebys_no", "EBYS / Kayıt No", "[Sayı No]"),
            FieldSpec("onceki_durum", "Önceki Başvuru Durumu", "[Yanıt verilmedi (geçen süre: X gün) / Eksik veya gerekçesiz yanıt verildi]"),
            FieldSpec("olay_1", "Olay 1", "[GG.AA.YYYY]: [Somut işlem veya olay 1 — belge/karar tarihi]"),
            FieldSpec("olay_2", "Olay 2", "[GG.AA.YYYY]: [Somut işlem veya olay 2 — tekrarlayan örüntü]"),
            FieldSpec("olay_3", "Olay 3", "[GG.AA.YYYY]: [Tespit edilen mevzuat/usul aykırılığı]"),
            FieldSpec("mevzuat_atfi", "Kısa Mevzuat Atfı", "[2547 s.K. / 4982 s.K. / 2025/3 s. Cumhurbaşkanlığı Genelgesi / ilgili yönetmelik]"),
            FieldSpec("somut_talep", "Somut İzlem Talebi", "[İlgili EBYS başvurumun yazılı ve gerekçeli yanıtlanması / tarafsız inceleme başlatılması]"),
            FieldSpec("tarih", "Tarih", "[GG.AA.YYYY]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("ek_1", "Ek 1", "[EBYS kayıt numaralı önceki dilekçe]"),
            FieldSpec("ek_2", "Ek 2", "[Kronolojik özet ve ilgili resmî yazışma / duyuru çıktıları]"),
        ),
        body="""[Başvuru Kanalı: {kanal}]
Başvuru Konusu: {universite_adi} — {kisa_konu} İnceleme Talebi

1. Başvuran Bilgisi ve Kurum İlişkisi:
{universite_adi}, {birim_adi} bünyesinde {statu} olarak bulunmaktayım.
İletişim E-posta: {eposta}

2. Önceki Kurum İçi Başvuru Kaydı (Varsa):
- Tarih ve Birim: {onceki_tarih_birim}
- EBYS / Kayıt No: {ebys_no}
- Durum: {onceki_durum}

3. Olay Özeti (Kronolojik ve Yorumsuz):
- {olay_1}
- {olay_2}
- {olay_3}

4. İlgili Mevzuat / Politika Çerçevesi (Kısa Atıf):
{mevzuat_atfi}

5. Net ve Ölçülebilir Talep:
1. Yukarıda belirtilen {kisa_konu} hakkında yetkili birimce denetim ve
   inceleme yapılmasını,
2. {somut_talep},
3. Yapılan işlem ve sonuç hakkında tarafıma yazılı bilgi verilmesini

arz ederim.

Tarih: {tarih}
Ad Soyad: {ad_soyad}

Eklenen Belgeler (varsa, PDF ve kişisel verilerden arındırılmış):
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=9,
        title="2547 m. 13/b-4 Görevlendirme Gerekçe ve Yeniden Değerlendirme",
        legislation="2547 Sayılı Kanun m. 13/b-4 ve İYUK (m. 7, m. 11)",
        deadline_note="İdari yargı dava açma süresi tebliğden itibaren kural olarak 60 gündür ve hak düşürücüdür; İYUK m. 11 etkisini hukuk birimiyle teyit edin.",
        specific_note="Kadro birimi ihtiyacı, gidilen birimdeki somut hizmet gereği ve sürenin belirsizliği açıkça vurgulanmalıdır.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("kadro_birimi", "Kadro Birimi / Fakülte / Bölüm", "[Kadro Birimi / Fakülte / Bölüm Adı]"),
            FieldSpec("unvan_gorev", "Unvan / Görev", "[Unvan / Görev]"),
            FieldSpec("teblig_tarihi", "Tebliğ Tarihi", "[Tebliğ Tarihi: GG.AA.YYYY]"),
            FieldSpec("yazi_sayisi", "Görevlendirme Yazı Tarih ve EBYS No", "[Yazı Tarih ve EBYS Sayı No]"),
            FieldSpec("gorevlendirilen_birim", "Görevlendirilen Birim", "[Görevlendirilen Birim]"),
            FieldSpec("gorev_suresi", "Süre / Süresiz", "[Süre / Süresiz]"),
            FieldSpec("zamansal_baglanti", "Varsa Zamansal Bağlantı Notu", "[Varsa önceki itiraz/sendikal/etik başvuru tarih ve kayıt numarası ile bağlantı notu]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("sicil_no", "Unvan / Sicil No", "[Unvan / Sicil No]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Tebliğ edilen 13/b-4 görevlendirme yazısı kopyası]"),
            FieldSpec("ek_2", "Ek 2", "[Varsa önceki görevlendirme yazıları veya yürütülen ders/proje belgeleri]"),
        ),
        body="""T.C.
{universite_adi}
Rektörlük Makamı'na

Konu: 2547 Sayılı Kanun m. 13/b-4 Kapsamındaki Görevlendirme İşlemine İlişkin
      Somut Hizmet Gereği Gerekçesi ve Yeniden Değerlendirme Talebi

{tarih}

Kurumunuz {kadro_birimi} bünyesinde {unvan_gorev} olarak görev yapmaktayım.
Tarafıma {teblig_tarihi} tarihinde tebliğ edilen {yazi_sayisi} sayılı yazı ile
2547 sayılı Yükseköğretim Kanunu'nun 13/b-4 maddesi uyarınca
{gorevlendirilen_birim}'de {gorev_suresi} görevlendirilmeme karar verildiği
bildirilmiştir.

İlgili görevlendirme yazısında;
1. Mevcut birimimdeki ders, araştırma, laboratuvar veya idari hizmet ihtiyacı,
2. Görevlendirildiğim birimde uzmanlık alanıma ve kadro görev tanımıma uygun
   somut kamu yararı / hizmet gereği,
3. Görevlendirmenin başlangıç–bitiş süresi ve ölçütleri

açıkça ortaya konulmamıştır. {zamansal_baglanti}

İdare hukukunun kamu yararı, hizmet gerekleri, ölçülülük ve gerekçeli işlem
ilkeleri çerçevesinde; söz konusu görevlendirme işleminin yeniden
değerlendirilerek iptalini/kaldırılmasını, aksi hâlde görevlendirmenin somut
hizmet gereği ve süresinin tarafıma yazılı olarak bildirilmesini arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Unvan / Sicil No: {sicil_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=10,
        title="Engelli Öğrenci/Personel Makul Düzenleme ve Erişilebilirlik",
        legislation="5378 s. Kanun, 27672 s. RG Yönetmeliği ve 6701 s. Kanun",
        deadline_note="Sınav, dönem başı veya görev değişikliği öncesinde başvurun; ret/cevapsızlık hâlinde TİHEK ön başvuru süresi 30 gündür (6701 m. 17/2).",
        specific_note="6701 sayılı Kanun kapsamında makul düzenleme yapılmaması başlı başına ayrımcılık türüdür; somut düzenlemeyi ölçülebilir tanımlayın.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Rektörlük / Engelli Öğrenci Birimi / Personel Daire Başkanlığı]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Fakülte / Enstitü / Bölüm / Birim", "[Birim Adı]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Akademik Personel / İdari Personel]"),
            FieldSpec("no_sicil", "Öğrenci No / Sicil No", "[Öğrenci No / Sicil No]"),
            FieldSpec("rapor_bilgisi", "Dayanak Rapor Bilgisi (gizli veri eklemeden)", "[Engellilik/sağlık kurulu raporu tarih ve kurumu]"),
            FieldSpec("engel_durumu", "Mevcut Erişilebilirlik Engeli", "[Fiziksel erişim / sınav süresi ve ortamı / yardımcı teknoloji / görev yeri uyarlaması]"),
            FieldSpec("talep_duzenleme", "Talep Edilen Somut Makul Düzenleme", "[Örn. zemin kat derslik/ofis, ek sınav süresi, ekran okuyucu uyumlu materyal, esnek/uzaktan erişim]"),
            FieldSpec("onceki_basvuru", "Önceki Sözlü/Yazılı Başvuru (varsa)", "[GG.AA.YYYY tarihli başvuru / EBYS No]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Gerekli görülen ölçüde güncel sağlık/engellilik raporu örneği (kapalı zarf / Kişisel Veri gizliliği gözetilerek)]"),
            FieldSpec("ek_2", "Ek 2", "[Varsa önceki yazışma veya Engelli Öğrenci Birimi değerlendirme formu]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'ne

Konu: 5378 Sayılı Kanun, 27672 Sayılı RG Yönetmeliği ve 6701 Sayılı Kanun
      Kapsamında Makul Düzenleme ve Erişilebilirlik Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu} ({no_sicil}) olarak bulunmaktayım.
{rapor_bilgisi} uyarınca eğitim/çalışma faaliyetlerimi eşit koşullarda
sürdürebilmem için erişilebilirlik ve makul düzenleme ihtiyacı doğmuştur.

Mevcut Durum ve Erişilebilirlik Engeli:
- {engel_durumu}
- Önceki başvuru / bildirim (varsa): {onceki_basvuru}

Talep Edilen Somut ve Ölçülebilir Makul Düzenleme:
- {talep_duzenleme}

5378 sayılı Engelliler Hakkında Kanun, 14 Ağustos 2010 tarihli ve 27672 sayılı
Resmî Gazete'de yayımlanan Yükseköğretim Kurumları Engelliler Danışma ve
Koordinasyon Yönetmeliği ile 6701 sayılı Türkiye İnsan Hakları ve Eşitlik
Kurumu Kanunu (makul düzenleme yükümlülüğü ve ayrımcılık yasağı) çerçevesinde;
kişisel sağlık verilerimin gizliliği gözetilerek yukarıdaki makul düzenlemelerin
uygulanmasını ve alınacak kararın/takvimin tarafıma yazılı olarak bildirilmesini
arz ederim.

*(İşbu başvuru, 6701 sayılı Kanun'un 17/2 maddesi uyarınca gerekli hâllerde
muhataba ön başvuru niteliğindedir.)*

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci / Sicil No: {no_sicil}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=11,
        title="Doğum / Süt / Bakım İzni Sonrası Hak ve Görev İadesi",
        legislation="657 s. Kanun m. 104, 108 / 4857 s. Kanun m. 74, 2547 ve 6701 s. Kanun",
        deadline_note="İzin dönüşü fiili değişiklikten itibaren İYUK (60 gün) ve TİHEK ön başvuru (30 gün) sürelerini takip edin.",
        specific_note="Nöbet/ders yükü, hazırlık ödeneği gibi mali hak kesintileri ve önceki oda/görev koşullarının iadesini ayrı ayrı listeleyin.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Rektörlük / Fakülte Dekanlığı / Personel Daire Başkanlığı]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Görev Birimi / Bölüm", "[Birim / Fakülte / Bölüm Adı]"),
            FieldSpec("statu_unvan", "Statü / Unvan / Sicil No", "[Statü / Unvan / Sicil No]"),
            FieldSpec("izin_turu", "Kullanılan İzin Türü ve Tarihleri", "[Doğum/analık izni / süt izni / yarım çalışma / ücretsiz bakım izni: GG.AA.YYYY - GG.AA.YYYY]"),
            FieldSpec("donus_tarihi", "Göreve Dönüş Tarihi", "[GG.AA.YYYY]"),
            FieldSpec("hak_kaybi", "Tespit Edilen Hak / Görev Kaybı", "[Görev/ders/oda değişikliği, nöbet muafiyeti ihlali, hazırlık ödeneği veya ek ödeme kesintisi vb.]"),
            FieldSpec("statu_mevzuat", "Statüye Göre İlgili Hükümler", "[657 m. 104, 108 ve Ek m. 43 / 4857 m. 74 ve TBK m. 417]"),
            FieldSpec("talep_ozeti", "İade / Düzeltme Talebi", "[Önceki görev, ders/çalışma düzeni ve eksik ödenen mali hakların iadesi; süt/bakım izni saatlerinin güvenceye alınması]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[İzin onay ve göreve başlama yazısı kopyaları]"),
            FieldSpec("ek_2", "Ek 2", "[Varsa görev/ders/nöbet çizelgesi veya bordro/ödeme kesintisi belgesi]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'ne

Konu: Doğum / Süt / Bakım İzni Sonrası Görev, Çalışma Koşulları ve Mali
      Hakların İadesi Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu_unvan} olarak görev yapmaktayım.
{izin_turu} kapsamında yasal iznimi kullanarak {donus_tarihi} tarihinde
görevime dönmüş bulunmaktayım.

İzin kullanımım / göreve dönüşüm sonrasında tarafımla ilgili olarak aşağıdaki
değişiklik ve hak kayıpları yaşanmıştır:
- {hak_kaybi}

{statu_mevzuat}, 2547 sayılı Yükseköğretim Kanunu'nun ilgili hükümleri,
2025/3 sayılı Cumhurbaşkanlığı Genelgesi ve 6701 sayılı Kanun'un ayrımcılık
yasağı hükümleri (cinsiyet, medeni hâl ve ailevi yükümlülükler temelli farklı
muamele yasağı) çerçevesinde;

1. {talep_ozeti},
2. Yasal izin kullanımına bağlı hiçbir dezavantajlı uygulama veya yaptırım
   tesis edilmemesinin sağlanması,
3. Talebim hakkında tesis edilen işlemin gerekçeleriyle birlikte tarafıma
   yazılı olarak bildirilmesi

hususunda gereğini arz ederim.

*(İşbu başvuru, gerekli hâllerde 6701 sayılı Kanun'un 17/2 maddesi uyarınca
muhataba ön başvuru niteliğindedir.)*

Saygılarımla.

Ad Soyad: {ad_soyad}
Statü / Unvan / Sicil No: {statu_unvan}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=12,
        title="Staj, Klinik Rotasyon ve Güvenli Rotasyon Değişikliği Talebi",
        legislation="3308 s. Kanun, 5510 m. 5/b, 6331 s. İSG Kanunu, 6098 TBK m. 417",
        deadline_note="Acil güvenlik/İSG riskinde beklemeksizin aynı gün yazılı bildirim yapın; olağan değişiklikte rotasyon takviminden önce başvurun.",
        specific_note="İkili başvuru kanalı (üniversite + ev sahibi kurum) kullanın; klinik vaka notlarında hasta verisi/PII bulundurmayın.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Fakülte / Dekanlık / Staj ve Uygulama Koordinatörlüğü]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Bölüm / Program / Anabilim Dalı", "[Bölüm / Program / Anabilim Dalı]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Uzmanlık Öğrencisi / Stajyer]"),
            FieldSpec("rotasyon_donemi", "Staj / Rotasyon Dönemi", "[Başlangıç - Bitiş Tarihi]"),
            FieldSpec("ev_sahibi_kurum", "Ev Sahibi Kurum / Birim", "[Ev Sahibi Kurum / Klinik / İşletme]"),
            FieldSpec("olay_ozeti", "Tarihli Olay Özeti (PII/Hasta Verisi Yok)", "[GG.AA.YYYY]: [Kapsam dışı yük, nöbet/dinlenme ihlali veya güvenlik riski]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("ogrenci_no", "Öğrenci No", "[Öğrenci No]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Staj / klinik rotasyon görev planı veya protokol kopyası]"),
            FieldSpec("ek_2", "Ek 2", "[Tarihli olay günlüğü özeti (hasta/üçüncü kişi verisi arındırılmış)]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'ne

Konu: Staj / Klinik Rotasyon Yetki Boşluğu Bildirimi ve Güvenli Rotasyon
      Değişikliği Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu} olarak öğrenim görmekteyim.
{rotasyon_donemi} döneminde {ev_sahibi_kurum} nezdinde yürütülen staj / klinik
rotasyon / saha uygulaması sırasında aşağıdaki sorunlar yaşanmıştır:
- {olay_ozeti}

3308 sayılı Kanun, 5510 sayılı Kanun m. 5/b, 6331 sayılı İSG Kanunu, 6098
sayılı TBK m. 417 ve 2025/3 sayılı Cumhurbaşkanlığı Genelgesi kapsamında;

1. Staj/rotasyon kapsamı ve yetki sınırlarının ev sahibi kurumla yazılı olarak
   netleştirilmesini (ikili kanal bildirimi),
2. Dönem veya kredi kaybı oluşmaksızın misillemesiz rotasyon/staj yeri
   değişikliği veya güvenli uygulama planı oluşturulmasını,
3. Başvurumun gizlilik ilkesi gözetilerek değerlendirilmesini ve sonucun
   tarafıma yazılı olarak bildirilmesini

arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci No: {ogrenci_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=13,
        title="Yapay Zekâ Tespit Aracı (AI Detector) Usuli İtiraz Dilekçesi",
        legislation="2547 sayılı Kanun m. 54 ve İlgili Sınav/Değerlendirme Yönetmeliği",
        deadline_note="İtiraz/savunma süresi bildirimden itibaren yönetmelikte belirtilen sürede (genellikle 3–7 iş günü) kullanılmalıdır.",
        specific_note="Olasılıksal tespit skoru tek başına kesin delil değildir; sürüm geçmişi, literatür notları ve canlı doğrulama görüşmesi talep edin.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Fakülte / Enstitü / Bölüm Başkanlığı / Disiplin Komisyonu]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("program_adi", "Bölüm / Program Adı", "[Bölüm / Program Adı]"),
            FieldSpec("ogrenci_no", "Öğrenci No", "[Öğrenci No]"),
            FieldSpec("donem", "Akademik Yıl / Dönem", "[Akademik Yıl / Dönem]"),
            FieldSpec("calisma_adi", "Ders / Ödev / Tez Taslağı", "[Ders Kodu / Çalışma Adı]"),
            FieldSpec("bildirim_tarihi", "Bildirim Tarihi", "[GG.AA.YYYY]"),
            FieldSpec("arac_adi", "Tespit Aracı Adı", "[Yapay zekâ tespit aracı adı]"),
            FieldSpec("islem_turu", "İtiraz Edilen İşlem", "[not sıfırlama / intihal şüphesi / disiplin işlemi]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Zaman damgalı taslak/sürüm geçmişi özeti]"),
            FieldSpec("ek_2", "Ek 2", "[Okuma notları, kaynakça ve ham çalışma çıktıları]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'na

Konu: Yapay Zekâ Tespit Aracı Skoruna Dayalı İşleme İtiraz ve
      Gerekçeli / Canlı Değerlendirme Talebi

{tarih}

{program_adi} programı {ogrenci_no} numaralı öğrencisiyim. {donem} döneminde
teslim ettiğim {calisma_adi} çalışmasına ilişkin olarak {bildirim_tarihi}
tarihinde {arac_adi} çıktısına dayanılarak {islem_turu} bildirimi tarafıma
iletilmiştir.

Olasılıksal yapay zekâ tespit araçları kesin kanıt niteliği taşımamakta olup
özellikle akademik kalıp ifadelerde yanlış pozitif sonuçlar üretebilmektedir.
Söz konusu çalışma özgün olarak hazırlanmış olup yazım sürecine ait sürüm
geçmişi ve araştırma notları ekte sunulmaktadır.

2547 sayılı Kanun m. 54 uyarınca savunma ve adil inceleme hakkım kapsamında;
1. Kullanılan tespit aracının raporunun, sürüm bilgisinin ve esas alınan
   yönetmelik/rubrik hükmünün tarafıma yazılı olarak bildirilmesini,
2. Ekteki zaman damgalı sürüm geçmişi, literatür notları ve kaynakçanın
   değerlendirmeye alınmasını,
3. Gerekirse tarafsız ikinci okuyucu huzurunda canlı/sözlü akademik doğrulama
   görüşmesi yapılmasını,
4. Sonucun gerekçeli ve yazılı olarak bildirilmesini

arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci No: {ogrenci_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
    TemplateSpec(
        id=14,
        title="Başvuru Sonrası Misilleme Bildirimi ve Koruyucu Dondurma (Standstill)",
        legislation="2025/3 s. Cumhurbaşkanlığı Genelgesi, 657 m. 21, 6701, 6098 TBK m. 417",
        deadline_note="Misilleme göstergesi ortaya çıktıktan sonra gecikmeksizin başvurun; 30/60/180 gün izleme takvimi talep edin.",
        specific_note="Önceki başvurunun EBYS numarası ile başvuru öncesi/sonrası değişimi gösteren tarihli belgeleri mutlaka ekleyin.",
        fields=(
            FieldSpec("universite_adi", "Üniversite Adı", "[Üniversite Adı]"),
            FieldSpec("muhatap_birim", "Muhatap Birim", "[Rektörlük / Kampüs Ombudsmanlık / Psikolojik Tacizle Mücadele Birimi]"),
            FieldSpec("tarih", "Tarih", "[Tarih: GG.AA.YYYY]"),
            FieldSpec("birim_adi", "Birim / Fakülte / Enstitü", "[Birim / Fakülte / Enstitü / Bölüm]"),
            FieldSpec("statu", "Statü", "[Öğrenci / Araştırma Görevlisi / Öğretim Elemanı / İdari Personel]"),
            FieldSpec("onceki_tarih", "Önceki Başvuru Tarihi", "[GG.AA.YYYY]"),
            FieldSpec("onceki_ebys", "Önceki EBYS / Kayıt No", "[EBYS / Kayıt No]"),
            FieldSpec("misilleme_ozeti", "Misilleme İşlemi Özeti", "[Tarihli görev/jüri/not/oda/erişim veya sözleşme değişikliği]"),
            FieldSpec("dondurulacak_islem", "Dondurulması İstenen İşlem", "[not / jüri / görevlendirme / sözleşme / erişim değişikliği]"),
            FieldSpec("statu_mevzuat", "Statüye Göre İlgili Kanun", "[657 m. 21 / 2547 / 4857 ve TBK m. 417]"),
            FieldSpec("ad_soyad", "Ad Soyad", "[Ad Soyad]"),
            FieldSpec("sicil_ogrenci_no", "Öğrenci / Sicil No", "[Öğrenci veya Sicil No]"),
            FieldSpec("eposta", "Kurumsal E-posta", "ad.soyad@ornek.edu.tr"),
            FieldSpec("ek_1", "Ek 1", "[Önceki başvuru/tanıklık belgesi ve EBYS kayıt numarası]"),
            FieldSpec("ek_2", "Ek 2", "[Başvuru öncesi ve sonrası durumu gösteren tarihli belgeler]"),
        ),
        body="""T.C.
{universite_adi}
{muhatap_birim}'ne

Konu: Başvuru Sonrası Misilleme Bildirimi ve Koruyucu Dondurma
      (Standstill) Tedbiri Talebi

{tarih}

Kurumunuz {birim_adi} bünyesinde {statu} olarak görev yapmaktayım / öğrenim
görmekteyim. {onceki_tarih} tarihli ve {onceki_ebys} sayılı iyi niyetli
başvurumun / tanıklığımın ardından aşağıdaki olumsuz işlem ortaya çıkmıştır:
- {misilleme_ozeti}

6 Mart 2025 tarihli 2025/3 sayılı Cumhurbaşkanlığı Genelgesi, {statu_mevzuat}
ve 6701 sayılı Kanun hükümleri uyarınca başvuru veya tanıklık nedeniyle
cezalandırıcı/dışlayıcı işlem tesis edilemez. Bu kapsamda;

1. İnceleme sonuçlanıncaya kadar hakkımdaki {dondurulacak_islem} işleminin
   geçici olarak dondurulmasını (standstill),
2. İnceleme ve karar süreçlerinde çıkar çatışması bulunan kişilerin
   görevlendirilmemesini,
3. Başvurumun 30., 60. ve 180. gün misilleme izleme takvimine alınmasını ve
   yapılan işlemin gerekçeli olarak tarafıma yazılı bildirilmesini

arz ederim.

Saygılarımla.

Ad Soyad: {ad_soyad}
Öğrenci / Sicil No: {sicil_ogrenci_no}
Kurumsal E-posta: {eposta}
İmza:

Ekler:
1. {ek_1}
2. {ek_2}""",
    ),
)

TEMPLATES_BY_ID: dict[int, TemplateSpec] = {t.id: t for t in TEMPLATES}


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")


def render_petition(spec: TemplateSpec, values: dict[str, str]) -> str:
    resolved: dict[str, str] = {}
    for field in spec.fields:
        raw = values.get(field.key, "")
        text = str(raw).strip() if raw is not None else ""
        resolved[field.key] = text if text else field.sample

    note_block = (
        f"Şablon #{spec.id}: {spec.title}\n"
        f"İlgili Mevzuat: {spec.legislation}\n"
        f"Kritik Süre Notu: {spec.deadline_note}\n"
        f"Uygulama Notu: {spec.specific_note}\n"
        "--------------------------------------------------------------------------------"
    )
    body = spec.body.format_map(resolved)
    return f"{DISCLAIMER_HEADER}\n{note_block}\n\n{body}\n"


def list_templates() -> str:
    lines = [
        "akademik-ayna — Dilekçe Taslağı Şablonları (%100 Yerel CLI)",
        "=" * 78,
    ]
    for spec in TEMPLATES:
        lines.append(f"[{spec.id:2d}] {spec.title}")
        lines.append(f"     Mevzuat: {spec.legislation}")
        lines.append(f"     Süre   : {spec.deadline_note}")
        lines.append("-" * 78)
    lines.append(
        "Örnek: python araclar-ve-sablonlar/acik-veri-ve-hesaplayicilar/"
        "dilekce_uretici.py --template 9 --sample"
    )
    return "\n".join(lines) + "\n"


def load_json_values(json_path: Path, spec: TemplateSpec) -> dict[str, str]:
    if not json_path.exists():
        raise FileNotFoundError(f"JSON dosyası bulunamadı: {json_path}")
    raw_text = json_path.read_text(encoding="utf-8-sig")
    data: Any = json.loads(raw_text)
    if not isinstance(data, dict):
        raise ValueError("JSON dosyası üst düzeyde bir nesne (sözlük) olmalıdır.")

    valid_keys = {f.key for f in spec.fields}
    extra_keys = sorted(set(data.keys()) - valid_keys)
    if extra_keys:
        print(
            f"Uyarı: Şablon #{spec.id} tarafından kullanılmayan alanlar yok sayıldı: "
            + ", ".join(extra_keys),
            file=sys.stderr,
        )
    return {k: "" if v is None else str(v) for k, v in data.items()}


def collect_interactive_values(spec: TemplateSpec) -> dict[str, str]:
    print(f"=== Şablon #{spec.id}: {spec.title} ===", file=sys.stderr)
    print(f"Mevzuat: {spec.legislation}", file=sys.stderr)
    print("Not: Boş bırakıp Enter'a basarsanız varsayılan yer tutucu korunur.\n", file=sys.stderr)
    values: dict[str, str] = {}
    for field in spec.fields:
        prompt = f"{field.label} [{field.sample}]: "
        try:
            answer = input(prompt)
        except EOFError:
            answer = ""
        values[field.key] = answer.strip()
    return values


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "akademik-ayna %100 yerel dilekçe taslağı üreticisi "
            "(Python 3.10+, yalnızca standart kütüphane)."
        )
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="Tüm 14 şablonu ID, başlık, mevzuat ve kritik süre hatırlatmasıyla listeler.",
    )
    parser.add_argument(
        "--template",
        type=int,
        choices=range(1, 15),
        metavar="1..14",
        help="Kullanılacak dilekçe şablonu numarası (1..14).",
    )
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "--sample",
        action="store_true",
        help="İzinli yer tutucularla örnek dilekçe taslağı üretir.",
    )
    mode_group.add_argument(
        "--json-input",
        type=Path,
        metavar="DOSYA",
        help="Yerel JSON dosyasındaki alanlarla şablonu doldurur.",
    )
    mode_group.add_argument(
        "--interactive",
        action="store_true",
        help="Terminalden adım adım alanları sorarak doldurur.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        metavar="DOSYA",
        help="Çıktıyı belirtilen UTF-8 dosyaya yazar (verilmezse konsola basar).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    configure_stdio()
    args = parse_args(argv)

    if args.list:
        text = list_templates()
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text, encoding="utf-8")
            print(f"Liste kaydedildi: {args.output}", file=sys.stderr)
        else:
            print(text, end="")
        return 0

    if args.template is None:
        print(
            "Hata: --list veya --template <1..14> argümanlarından birini belirtmelisiniz.",
            file=sys.stderr,
        )
        return 2

    spec = TEMPLATES_BY_ID[args.template]

    try:
        if args.sample:
            values: dict[str, str] = {}
        elif args.json_input is not None:
            values = load_json_values(args.json_input, spec)
        elif args.interactive:
            values = collect_interactive_values(spec)
        else:
            print(
                "Hata: --template ile birlikte --sample, --json-input <dosya> "
                "veya --interactive seçeneklerinden birini belirtin.",
                file=sys.stderr,
            )
            return 2
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Hata: {exc}", file=sys.stderr)
        return 1

    rendered = render_petition(spec, values)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Dilekçe taslağı kaydedildi: {args.output}", file=sys.stderr)
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
