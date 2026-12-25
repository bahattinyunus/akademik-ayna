/* Otomatik uretilmis dosya - elle duzenlemeyin.
 * Kaynak: araclar-ve-sablonlar/dogrulama-araclari/site_senkronize.py
 */
window.AKADEMIK_AYNA_DATA = {
  "eksen_risk_matrisi": {
    "AA": {
      "kritik": 6,
      "orta_yuksek": 0,
      "toplam": 8,
      "yuksek": 2
    },
    "AD": {
      "kritik": 1,
      "orta_yuksek": 2,
      "toplam": 7,
      "yuksek": 4
    },
    "ID": {
      "kritik": 2,
      "orta_yuksek": 1,
      "toplam": 7,
      "yuksek": 4
    },
    "OA": {
      "kritik": 3,
      "orta_yuksek": 1,
      "toplam": 8,
      "yuksek": 4
    }
  },
  "meta": {
    "blob_base": "https://github.com/bahattinyunus/akademik-ayna/blob/main/",
    "depo_url": "https://github.com/bahattinyunus/akademik-ayna",
    "derleme_tarihi": "2026-12-25",
    "kaynaklar": [
      "veri-setleri/dogrulanmis_saha_calismalari.csv",
      "veri-setleri/oruntu_frekans_ve_risk_haritasi.csv",
      "veri-setleri/akademik_literatur_openalex.csv",
      "veri-setleri/literatur_yillik_trend_openalex.csv",
      "veri-setleri/pubmed_akademik_mobbing.csv",
      "veri-setleri/turkiye_universiteleri_acik_envanter.csv",
      "veri-setleri/yargi_ictihat_veritabani.csv",
      "veri-setleri/resmi_sikayet_zaman_serisi.csv",
      "saha-istihbarati/resmi-sikayet-istatistikleri.md"
    ],
    "lisans_icerik": "CC BY-SA 4.0",
    "lisans_kod": "MIT",
    "surum": "v6.0"
  },
  "oruntuler": [
    {
      "baslik": "Keyfi ve gerekcesiz notlandirma",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md",
      "eksen": "OA",
      "kod": "OA-01",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum/Sikayetvar",
        "Literatur"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Tez ve danismanlik kilidi",
      "birincil_kok_neden": "makro_tekelci_bagimlilik",
      "cozum_dokumani": "cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md",
      "eksen": "OA",
      "kod": "OA-02",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "KDK",
        "Forum",
        "Literatur",
        "Nature"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Kapsam disi angarya",
      "birincil_kok_neden": "mikro_otorite_kulturu",
      "cozum_dokumani": "cozum-tasarimlari/ombudsmanlik-modeli.md",
      "eksen": "OA",
      "kod": "OA-03",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "TTB",
        "Sendika",
        "Forum"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Kamusal asagilama ve hedef alma",
      "birincil_kok_neden": "mikro_otorite_kulturu",
      "cozum_dokumani": "cozum-tasarimlari/ombudsmanlik-modeli.md",
      "eksen": "OA",
      "kod": "OA-04",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "TTB",
        "Literatur"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Burs laboratuvar ve referans baskisi",
      "birincil_kok_neden": "makro_guvencesizlik",
      "cozum_dokumani": "cozum-tasarimlari/es-danismanlik-ve-degisiklik-protokolu.md",
      "eksen": "OA",
      "kod": "OA-05",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "Basin/TBMM",
        "Bursiyer"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Ogrenci emeginin haksiz sahiplenilmesi",
      "birincil_kok_neden": "makro_nicel_baski",
      "cozum_dokumani": "araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md",
      "eksen": "OA",
      "kod": "OA-06",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Literatur",
        "Sendika",
        "YAYEK"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Yoklama devamsizlik ve mazeret sinavi baskisi",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md",
      "eksen": "OA",
      "kod": "OA-07",
      "risk_seviyesi": "orta_yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum/Sikayetvar",
        "Ogrenci"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Gorus kimlik veya sikayet gecmisi temelli ayrimcilik ve fisleme kaygisi",
      "birincil_kok_neden": "makro_denetim_catismasi",
      "cozum_dokumani": "cozum-tasarimlari/ombudsmanlik-modeli.md",
      "eksen": "OA",
      "kod": "OA-08",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "TIHEK",
        "CIMER"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/ogrenci-akademisyen.md"
    },
    {
      "baslik": "Kadro ve ilan engelleme",
      "birincil_kok_neden": "makro_tekelci_bagimlilik",
      "cozum_dokumani": "hukuki-ve-idari-rehber/basvuru-yol-haritasi.md",
      "eksen": "AA",
      "kod": "AA-01",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Basin/TBMM",
        "Sayistay",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Juri ve degerlendirme manipulasyonu",
      "birincil_kok_neden": "makro_denetim_catismasi",
      "cozum_dokumani": "hukuki-ve-idari-rehber/basvuru-yol-haritasi.md",
      "eksen": "AA",
      "kod": "AA-02",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Danistay",
        "Sayistay",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Haksiz yazarlik ve proje emegi gaspi",
      "birincil_kok_neden": "makro_nicel_baski",
      "cozum_dokumani": "araclar-ve-sablonlar/proje-yazarlik-ve-katki-protokolu.md",
      "eksen": "AA",
      "kod": "AA-03",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "YAYEK",
        "Literatur",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Orantisiz ders ve komisyon yuku ile yildirma",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "araclar-ve-sablonlar/kampus-iklim-anketi.md",
      "eksen": "AA",
      "kod": "AA-04",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "TTB",
        "Sendika",
        "Basin/TBMM"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Akademik izolasyon ve karar disina itme",
      "birincil_kok_neden": "mikro_seyirci_etkisi",
      "cozum_dokumani": "cozum-tasarimlari/ombudsmanlik-modeli.md",
      "eksen": "AA",
      "kod": "AA-05",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Literatur",
        "Yargitay",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Misilleme amacli disiplin sorusturmasi",
      "birincil_kok_neden": "makro_denetim_catismasi",
      "cozum_dokumani": "araclar-ve-sablonlar/dilekce-iskeletleri.md",
      "eksen": "AA",
      "kod": "AA-06",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Sendika",
        "Danistay",
        "Basin/TBMM"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "2547 m. 13/b-4 gecici gorevlendirme ve surgun yoluyla yildirma",
      "birincil_kok_neden": "makro_tekelci_bagimlilik",
      "cozum_dokumani": "araclar-ve-sablonlar/dilekce-iskeletleri.md",
      "eksen": "AA",
      "kod": "AA-07",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Basin/TBMM",
        "IdareMahk",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Dogum hastalik veya bakim izni sonrasi dislama ve istifaya zorlama",
      "birincil_kok_neden": "makro_guvencesizlik",
      "cozum_dokumani": "hukuki-ve-idari-rehber/mevzuat-ozeti.md",
      "eksen": "AA",
      "kod": "AA-08",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "TIHEK",
        "TTB",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akademisyen-akademisyen.md"
    },
    {
      "baslik": "Devrecilik ve kidem baskisi",
      "birincil_kok_neden": "mikro_otorite_kulturu",
      "cozum_dokumani": "cozum-tasarimlari/topluluk-davranis-kurallari.md",
      "eksen": "AD",
      "kod": "AD-01",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "Literatur",
        "TTB"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Ders notu cikmis soru ve kaynak tekeli",
      "birincil_kok_neden": "mikro_devrecilik",
      "cozum_dokumani": "cozum-tasarimlari/acik-kaynak-arsiv-protokolu.md",
      "eksen": "AD",
      "kod": "AD-02",
      "risk_seviyesi": "orta_yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "Ogrenci"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Kulup ve proje takimlarinda kliklesme",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "cozum-tasarimlari/topluluk-davranis-kurallari.md",
      "eksen": "AD",
      "kod": "AD-03",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "Basin/TBMM"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Kapali mesajlasma gruplarinda dislama ve hedef gosterme",
      "birincil_kok_neden": "makro_dijital_denetimsizlik",
      "cozum_dokumani": "cozum-tasarimlari/topluluk-davranis-kurallari.md",
      "eksen": "AD",
      "kod": "AD-04",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum",
        "Literatur"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Cevrim ici ifsa ve linc sarmali",
      "birincil_kok_neden": "makro_dijital_denetimsizlik",
      "cozum_dokumani": "hukuki-ve-idari-rehber/delil-ve-kvkk-rehberi.md",
      "eksen": "AD",
      "kod": "AD-05",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Dijital",
        "KVKK",
        "Basin"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Grup odevi proje emegi somurusu ve sosyal izolasyon",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "cozum-tasarimlari/seffaf-degerlendirme-rubrigi.md",
      "eksen": "AD",
      "kod": "AD-06",
      "risk_seviyesi": "orta_yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum/Sikayetvar",
        "Ogrenci"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Yurt kampus ve sinav ithami kaynakli dijital kutuplasma",
      "birincil_kok_neden": "makro_dijital_denetimsizlik",
      "cozum_dokumani": "saha-istihbarati/dijital-sikayet-ve-kampus-dinamikleri.md",
      "eksen": "AD",
      "kod": "AD-07",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Dijital",
        "Basin",
        "KVKK"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/akran-ve-dijital-zorbalik.md"
    },
    {
      "baslik": "Gecici ve sozlesmeli statu kirilganligi",
      "birincil_kok_neden": "makro_guvencesizlik",
      "cozum_dokumani": "hukuki-ve-idari-rehber/mevzuat-ozeti.md",
      "eksen": "ID",
      "kod": "ID-01",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "Basin/TBMM",
        "EBSAM",
        "Sendika"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Belirsiz gorev tanimi ve sinirsiz talep",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "araclar-ve-sablonlar/iletisim-ve-sinir-koyma-sablonlari.md",
      "eksen": "ID",
      "kod": "ID-02",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Sendika",
        "ALO170",
        "Literatur"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Burokratik oyalama ve evrak kayitsizligi",
      "birincil_kok_neden": "makro_denetim_catismasi",
      "cozum_dokumani": "hukuki-ve-idari-rehber/basvuru-yol-haritasi.md",
      "eksen": "ID",
      "kod": "ID-03",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "KDK",
        "Otopsi",
        "Forum"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Basvurularin cevapsiz birakilmasi",
      "birincil_kok_neden": "makro_denetim_catismasi",
      "cozum_dokumani": "araclar-ve-sablonlar/dilekce-iskeletleri.md",
      "eksen": "ID",
      "kod": "ID-04",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "KDK",
        "CIMER",
        "Forum"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Calisma ve erisim imkanlarinin keyfi kisitlanmasi",
      "birincil_kok_neden": "mikro_ortuk_saldirganlik",
      "cozum_dokumani": "cozum-tasarimlari/ombudsmanlik-modeli.md",
      "eksen": "ID",
      "kod": "ID-05",
      "risk_seviyesi": "yuksek",
      "saha_sinyal_kaynaklari": [
        "Basin/TBMM",
        "Sendika",
        "Idari"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Ogrenci isleri ve enstitu iletisimsizligi belge ve intibak gecikmesi",
      "birincil_kok_neden": "makro_seffaflik",
      "cozum_dokumani": "hukuki-ve-idari-rehber/basvuru-yol-haritasi.md",
      "eksen": "ID",
      "kod": "ID-06",
      "risk_seviyesi": "orta_yuksek",
      "saha_sinyal_kaynaklari": [
        "Forum/Sikayetvar",
        "Ogrenci"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    },
    {
      "baslik": "Engelli ve uluslararasi ogrenci personel erisim ve uyum ihmali",
      "birincil_kok_neden": "makro_guvencesizlik",
      "cozum_dokumani": "araclar-ve-sablonlar/ornek-universite-yonergesi.md",
      "eksen": "ID",
      "kod": "ID-07",
      "risk_seviyesi": "kritik",
      "saha_sinyal_kaynaklari": [
        "TIHEK",
        "ILKE",
        "Mevzuat"
      ],
      "taksonomi_dokumani": "vaka-taksonomisi/idari-surecler.md"
    }
  ],
  "ozet_kpi": {
    "alo170_kumulatif": 164355,
    "arastirma_rapor_sayisi": 17,
    "dilekce_iskelet_sayisi": 14,
    "ictihat_sayisi": 35,
    "iletisim_sablon_sayisi": 12,
    "literatur_openalex_sayisi": 191,
    "literatur_pubmed_sayisi": 64,
    "oruntu_sayisi": 30,
    "politika_taranan_universite_sayisi": 29,
    "saha_kayit_sayisi": 44,
    "saha_rapor_sayisi": 8,
    "universite_envanter_sayisi": 242,
    "universite_kamu_payi": 6.85,
    "veri_seti_sayisi": 8,
    "zaman_serisi_sayisi": 47
  },
  "resmi_seriler": {
    "alo170_dagilim": {
      "baz_donem": "19 Mart 2011–30 Kasım 2024 (144.392 başvuru)",
      "cinsiyet_erkek_yuzde": 82,
      "cinsiyet_kadin_yuzde": 18,
      "en_sik_konular_yuzde": 50,
      "kamu_ici_ilk_uc": [
        {
          "kurum": "Hastaneler / sağlık kurumları",
          "yuzde": 16.64
        },
        {
          "kurum": "Millî Eğitim Bakanlığı (MEB)",
          "yuzde": 12.0
        },
        {
          "kurum": "Üniversite personeli",
          "yuzde": 6.85
        }
      ],
      "kamu_sektor_yuzde": 19,
      "ozel_sektor_yuzde": 81
    },
    "alo170_eksik_yillar": [
      2021,
      2023,
      2024,
      2025
    ],
    "alo170_kumulatif": [
      {
        "deger": 133637,
        "donem": "Kasım 2023",
        "not": "19 Mart 2011'den itibaren"
      },
      {
        "deger": 144392,
        "donem": "30 Kasım 2024",
        "not": "ÇSGB TBMM sunumu"
      },
      {
        "deger": 145308,
        "donem": "2024 sonu",
        "not": "Resmî yıl sonu toplamı"
      },
      {
        "deger": 164355,
        "donem": "Ağustos 2025",
        "not": "Bilgi edinme / TBMM gündemi (günde ort. 31 çalışan)"
      }
    ],
    "alo170_yillik": [
      {
        "deger": 2001,
        "not": "19 Mart–yıl sonu (Trakya Üniv. derlemesi)",
        "yil": 2011
      },
      {
        "deger": 2850,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2012
      },
      {
        "deger": 4870,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2013
      },
      {
        "deger": 6659,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2014
      },
      {
        "deger": 9005,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2015
      },
      {
        "deger": 12877,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2016
      },
      {
        "deger": 17418,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2017
      },
      {
        "deger": 18700,
        "not": "2011–2020 serisi zirvesi (Trakya Üniv. derlemesi)",
        "yil": 2018
      },
      {
        "deger": 16703,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2019
      },
      {
        "deger": 11346,
        "not": "Trakya Üniv. derlemesi",
        "yil": 2020
      },
      {
        "deger": 12182,
        "not": "Tekil yıllık veri (TİHEK / ÇSGB); %81 özel / %19 kamu",
        "yil": 2022
      }
    ],
    "kdk_yillik": [
      {
        "not": "Devredenlerle 94.039 (olağanüstü dönem zirvesi)",
        "toplam": 90209,
        "universite_pay": null,
        "universite_sayi": null,
        "yil": 2020
      },
      {
        "not": "Üniversite alt kırılımı kamuya açık özetlerde yok",
        "toplam": 18843,
        "universite_pay": null,
        "universite_sayi": null,
        "yil": 2021
      },
      {
        "not": "Üniversite ve Fakülteler 1.185 (%6,65 — 3. sıra)",
        "toplam": 17816,
        "universite_pay": 6.65,
        "universite_sayi": 1185,
        "yil": 2022
      },
      {
        "not": "2013–2023 kümülatif toplam: 226.728",
        "toplam": 19317,
        "universite_pay": null,
        "universite_sayi": null,
        "yil": 2023
      },
      {
        "not": "Üniversite ve Fakülteler 987 (%6,69 — 3. sıra); KPR tutum/davranış 484 (%15,27)",
        "toplam": 14762,
        "universite_pay": 6.69,
        "universite_sayi": 987,
        "yil": 2024
      },
      {
        "not": "Yıllık +%42,49 artış; Kamu Personel Rejimi %30,40 (1. sıra)",
        "toplam": 21034,
        "universite_pay": null,
        "universite_sayi": null,
        "yil": 2025
      }
    ],
    "tihek_yillik": [
      {
        "ceza_tl": null,
        "ihlal_karari": null,
        "not": "",
        "toplam": 1185,
        "yil": 2021
      },
      {
        "ceza_tl": null,
        "ihlal_karari": null,
        "not": "Bazı ajans özetlerinde yaklaşık 2.200",
        "toplam": 2020,
        "yil": 2022
      },
      {
        "ceza_tl": null,
        "ihlal_karari": null,
        "not": "Yasal idari para cezası sınırı: 5.958–89.571 TL",
        "toplam": 2830,
        "yil": 2023
      },
      {
        "ceza_tl": null,
        "ihlal_karari": null,
        "not": "Münferit üst sınır karar örneği: 204.285 TL",
        "toplam": 2837,
        "yil": 2024
      },
      {
        "ceza_tl": 9807830,
        "ihlal_karari": 61,
        "not": "+%48 artış; 61 ayrımcılık ihlal kararı, 9.807.830 TL idari para cezası",
        "toplam": 4191,
        "yil": 2025
      }
    ]
  },
  "risk_ozeti": {
    "kritik": 12,
    "orta_yuksek": 4,
    "yuksek": 14
  },
  "saha_calismalari": [
    {
      "donem": "2011-2024",
      "kapsam_ve_hedef": "Mobbing kumulatif basvuru (19 Mart 2011 - 30 Kasim 2024)",
      "kayit_id": "VS-001",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "ALO 170 (CSGB)",
      "orneklem_veya_hacim": "144392",
      "raporlanan_metrik": "%81 ozel / %19 kamu; kamu ici hastane %16.64, MEB %12, universite %6.85",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2011-2024",
      "kapsam_ve_hedef": "Mobbing kumulatif basvuru (2024 sonu)",
      "kayit_id": "VS-002",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "ALO 170 (AA / CSGB)",
      "orneklem_veya_hacim": "145308",
      "raporlanan_metrik": "%82 erkek / %18 kadin; %50 istifaya zorlama, kotu muamele, gorev yeri degisikligi",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2011-2025",
      "kapsam_ve_hedef": "Mobbing kumulatif basvuru (Mart 2011 - Agustos 2025)",
      "kayit_id": "VS-003",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "ALO 170 (Bilgi edinme / TBMM gundemi)",
      "orneklem_veya_hacim": "164355",
      "raporlanan_metrik": "Gunde ortalama 31 calisan mobbing basvurusu",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2022",
      "kapsam_ve_hedef": "Yillik mobbing basvuru sayisi",
      "kayit_id": "VS-004",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "ALO 170 (TIHEK / CSGB)",
      "orneklem_veya_hacim": "12182",
      "raporlanan_metrik": "Tekil yillik mobbing basvurusu (2022)",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2018",
      "kapsam_ve_hedef": "Tekil yillik mobbing basvuru sayisi (2011-2020 serisi zirvesi)",
      "kayit_id": "VS-005",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "ALO 170 (Trakya Univ. derlemesi)",
      "orneklem_veya_hacim": "18700",
      "raporlanan_metrik": "2011'de 2001 olan yillik basvuru 2018'de 18700'e yukseldi",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2022",
      "kapsam_ve_hedef": "Universite ve Fakulteler idare bazli basvuru",
      "kayit_id": "VS-006",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "KDK (ombudsman.gov.tr)",
      "orneklem_veya_hacim": "1185",
      "raporlanan_metrik": "Toplam 17816 basvuru icinde %6.65 ile 3. en cok sikayet edilen idare grubu",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2024",
      "kapsam_ve_hedef": "Universite ve Fakulteler idare bazli basvuru",
      "kayit_id": "VS-007",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "KDK (ombudsman.gov.tr)",
      "orneklem_veya_hacim": "987",
      "raporlanan_metrik": "Toplam 14762 basvuru icinde %6.69 ile 3. sira; KPR tutum/davranis (mobbing dahil) 484 (%15.27)",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025",
      "kapsam_ve_hedef": "Toplam yeni basvuru ve konu dagilimi",
      "kayit_id": "VS-008",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "KDK (ombudsman.gov.tr)",
      "orneklem_veya_hacim": "21034",
      "raporlanan_metrik": "%42.49 artis; Kamu Personel Rejimi %30.40 (1. sira), Egitim-Ogretim/Genclik/Spor %9.12",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025",
      "kapsam_ve_hedef": "Toplam basvuru ve ayrimcilik yaptirimlari",
      "kayit_id": "VS-009",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "TIHEK (tihek.gov.tr)",
      "orneklem_veya_hacim": "4191",
      "raporlanan_metrik": "~%48 artis; 61 ayrimcilik ihlal kararinda toplam 9807830 TL idari para cezasi",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2023",
      "kapsam_ve_hedef": "Toplam yillik basvuru",
      "kayit_id": "VS-010",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "CIMER",
      "orneklem_veya_hacim": "7650000",
      "raporlanan_metrik": "Universite mezunu payi %47.3 (genel havuz)",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025",
      "kapsam_ve_hedef": "Toplam yillik basvuru",
      "kayit_id": "VS-011",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "CIMER",
      "orneklem_veya_hacim": "5525000",
      "raporlanan_metrik": "Alt kirilim (universite/mobbing) kamuya acik degil",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "28. Donem 4. YY",
      "kapsam_ve_hedef": "Toplam ve Egitim Hizmetleri dilekce sayisi",
      "kayit_id": "VS-012",
      "kaynak_rapor": "saha-istihbarati/resmi-sikayet-istatistikleri.md",
      "kurum_yazar": "TBMM Dilekce Komisyonu",
      "orneklem_veya_hacim": "17489",
      "raporlanan_metrik": "Calisma ve Sosyal Guvenlik 3131; Egitim Hizmetleri 930",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2024-2025",
      "kapsam_ve_hedef": "Uluslararasi ogrenci sayisi ve payi",
      "kayit_id": "VS-013",
      "kaynak_rapor": "saha-istihbarati/idari-personel-ve-kirilgan-gruplar-raporu.md",
      "kurum_yazar": "YOK (idari rapor verisi)",
      "orneklem_veya_hacim": "337119",
      "raporlanan_metrik": "Toplam yuksekogretim ogrencileri icinde %7.7 pay",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2021",
      "kapsam_ve_hedef": "Arastirma gorevlileri (50/d odakli saha raporu)",
      "kayit_id": "VS-014",
      "kaynak_rapor": "saha-istihbarati/akademisyen-ve-asistan-tanikliklari.md",
      "kurum_yazar": "EBSAM / Genc Memur-Sen",
      "orneklem_veya_hacim": "1122",
      "raporlanan_metrik": "%91.8 gelecek/issizlik kaygisi, %86.1 odaklanamama, %81.3 ozluk hak memnuniyetsizligi, %53.9 calisma ozgurlugu sorunu",
      "tur": "sendika_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2018",
      "kapsam_ve_hedef": "Akademisyenler (971 E / 919 K)",
      "kayit_id": "VS-015",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "OGESEN & Hitit Universitesi",
      "orneklem_veya_hacim": "1890",
      "raporlanan_metrik": "%62.5-%88.0 tekil davranis, %50 etik ihlal tanikligi, %67 etik ihlal bildirmeme",
      "tur": "sendika_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2017",
      "kapsam_ve_hedef": "Asistan hekimler (Turkiye geneli)",
      "kayit_id": "VS-016",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "TTB Asistan ve Genc Uzman Hekim Kolu",
      "orneklem_veya_hacim": "515",
      "raporlanan_metrik": "Itiraz edenlerde %93 mobbing, etmeyenlerde %82 korkudan susma, %68 en az bir kez istifa dusuncesi",
      "tur": "meslek_orgutu_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2015",
      "kapsam_ve_hedef": "Akademik personel (193 universite)",
      "kayit_id": "VS-017",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "OGESEN",
      "orneklem_veya_hacim": "5000+",
      "raporlanan_metrik": "%50 en buyuk sorun, %80 ilk uc sorun olarak mobbing",
      "tur": "sendika_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2014",
      "kapsam_ve_hedef": "Akademisyenler (oz-bildirim)",
      "kayit_id": "VS-018",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "OGEDER",
      "orneklem_veya_hacim": "1955",
      "raporlanan_metrik": "%37 dogrudan + %28 kismen mobbing; %84 yurt disinda gorev istegi",
      "tur": "dernek_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2020",
      "kapsam_ve_hedef": "Genel kamu calisanlari (kiyas)",
      "kayit_id": "VS-019",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Turkiye Kamu-Sen & Mobbing ile Mucadele Dernegi",
      "orneklem_veya_hacim": "1175",
      "raporlanan_metrik": "%80 mobbing bildirimi",
      "tur": "sendika_anketi",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2021",
      "kapsam_ve_hedef": "Kadin egitim calisanlari (kiyas)",
      "kayit_id": "VS-020",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Turk Egitim-Sen",
      "orneklem_veya_hacim": "11529",
      "raporlanan_metrik": "%57 mobbing (kaynak URL 404 nedeniyle ikincil ozet)",
      "tur": "sendika_anketi",
      "url_durumu": "ikincil_ozet_veya_eksik"
    },
    {
      "donem": "2026",
      "kapsam_ve_hedef": "Aile hekimligi asistan hekimleri",
      "kayit_id": "VS-021",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Sezgin vd. (BMC Med Educ)",
      "orneklem_veya_hacim": "406",
      "raporlanan_metrik": "%12.68 aktif mobbing + %12.70 kararsiz (modifiye 5 boyutlu olcek)",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2026",
      "kapsam_ve_hedef": "Hemsirelik ve ebelik akademisyenleri",
      "kayit_id": "VS-022",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Bilgic vd. (J Adv Nurs)",
      "orneklem_veya_hacim": "209",
      "raporlanan_metrik": "Mobbing ile sessiz istifa pozitif iliski (t=24.239, p<0.001)",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2026",
      "kapsam_ve_hedef": "Lisansustu hemsirelik ogrencileri",
      "kayit_id": "VS-023",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Ozcan vd. (BMC Med Educ)",
      "orneklem_veya_hacim": "209",
      "raporlanan_metrik": "Doktora ogrencisi/ars. gor. ve yonetici/kidemli fail baskin",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2024",
      "kapsam_ve_hedef": "Devlet univ. idari personel",
      "kayit_id": "VS-024",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Duman ve Sahin (Yuksekogretim Dergisi)",
      "orneklem_veya_hacim": "928",
      "raporlanan_metrik": "Yonetici korkusu meslektas/yasal surec korkusundan yuksek",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2019",
      "kapsam_ve_hedef": "Devlet univ. akademisyenleri",
      "kayit_id": "VS-025",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Ozturk (IBAD)",
      "orneklem_veya_hacim": "90",
      "raporlanan_metrik": "%54.4 mobbing, %68.8 yonetici fail, %55.6 sessiz kalma, %24.4 isi birakma istegi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2017",
      "kapsam_ve_hedef": "Ars. Gor. ve Dr. Ogr. Uyesi (3 il)",
      "kayit_id": "VS-026",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Seckin-Celik ve Minibas-Poussard",
      "orneklem_veya_hacim": "481",
      "raporlanan_metrik": "~%26 mobbing; devlet univ. vakif univ.'den anlamli yuksek",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2016",
      "kapsam_ve_hedef": "Akademisyenler (10 devlet univ.)",
      "kayit_id": "VS-027",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Cogenli ve Asunakutlu (Erzincan SBE)",
      "orneklem_veya_hacim": "400",
      "raporlanan_metrik": "%66.8 toplam (%42.0 dogrudan + %24.8 kismen)",
      "tur": "hakemli_makale",
      "url_durumu": "ikincil_ozet_veya_eksik"
    },
    {
      "donem": "2016",
      "kapsam_ve_hedef": "Anesteziyoloji asistan hekimleri",
      "kayit_id": "VS-028",
      "kaynak_rapor": "saha-istihbarati/saha-anketleri-ve-nicel-bulgular.md",
      "kurum_yazar": "Aykut vd. (TJAR)",
      "orneklem_veya_hacim": "101",
      "raporlanan_metrik": "%69.3 mobbing, %18 agir depresyon, %2 intihar girisimi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2019",
      "kapsam_ve_hedef": "Doktora ogrencileri (kuresel)",
      "kayit_id": "VS-029",
      "kaynak_rapor": "arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md",
      "kurum_yazar": "Nature PhD Survey (uluslararasi kiyas)",
      "orneklem_veya_hacim": "6320",
      "raporlanan_metrik": "%21 zorbalik (%48 danisman/PI), %21 ayrimcilik/taciz, %36 ruh sagligi yardim arayisi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2022",
      "kapsam_ve_hedef": "Doktora ogrencileri (kuresel)",
      "kayit_id": "VS-030",
      "kaynak_rapor": "arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md",
      "kurum_yazar": "Nature PhD Survey (uluslararasi kiyas)",
      "orneklem_veya_hacim": "3253",
      "raporlanan_metrik": "Program memnuniyeti %71->%62; ~%68 is-yasam dengesi zorlugu; %57 ruh sagligi endisesi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2007",
      "kapsam_ve_hedef": "Hemsirelik okulu ogretim elemanlari",
      "kayit_id": "VS-031",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Yildirim vd. (Nursing Ethics)",
      "orneklem_veya_hacim": "210",
      "raporlanan_metrik": "%91 mobbing gozlemi, %17 dogrudan maruziyet, %9 intihar dusuncesi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2014",
      "kapsam_ve_hedef": "Akademisyenler (AYMO olcek gelistirme)",
      "kayit_id": "VS-032",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Cogenli ve Asunakutlu (UUSBD)",
      "orneklem_veya_hacim": "—",
      "raporlanan_metrik": "Turkiye yuksekogretimine ozgu Akademisyenlere Yonelik Mobbing Olcegi (AYMO)",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2017",
      "kapsam_ve_hedef": "Devlet univ. arastirma gorevlileri",
      "kayit_id": "VS-033",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Ozturk ve Sahbudak (Sosyoloji Arastirmalari)",
      "orneklem_veya_hacim": "147",
      "raporlanan_metrik": "Mobbing ile is doyumu arasinda negatif anlamli iliski",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2018",
      "kapsam_ve_hedef": "Akademik ve idari personel kiyasi",
      "kayit_id": "VS-034",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Firat vd. (Researcher)",
      "orneklem_veya_hacim": "305",
      "raporlanan_metrik": "Idari personel akademik personele gore daha fazla mobbing bildirdi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2019",
      "kapsam_ve_hedef": "Akademisyen mobbing tezleri icerik analizi",
      "kayit_id": "VS-035",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Erdemir (Yuksekogretim Dergisi)",
      "orneklem_veya_hacim": "26 tez",
      "raporlanan_metrik": "YOK Ulusal Tez Merkezi (2006-2016) magduriyet araligi %4-%100",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2020",
      "kapsam_ve_hedef": "Arastirma gorevlileri (NAQ + sinizm)",
      "kayit_id": "VS-036",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Koc ve Keklik (HUJE)",
      "orneklem_veya_hacim": "293",
      "raporlanan_metrik": "Psikolojik iyi olusun mobbing, orgutsel sinizm ve kadro turu ile iliskisi",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2021",
      "kapsam_ve_hedef": "Lisansustu ogrenciler (nitel durum)",
      "kayit_id": "VS-037",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Guler vd. (Education and Youth Research)",
      "orneklem_veya_hacim": "10",
      "raporlanan_metrik": "Danisman kaynakli etik disi davranislar: tutum, ihmal ve emekten yararlanma",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2024",
      "kapsam_ve_hedef": "Universite hastanesi asistan doktorlar",
      "kayit_id": "VS-038",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Kaygusuz ve Demirer (KSU Tip Fak. Derg.)",
      "orneklem_veya_hacim": "—",
      "raporlanan_metrik": "LIPT ve Maslach: mobbing ile tukenmislik arasinda anlamli iliski",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025",
      "kapsam_ve_hedef": "Universite mobbing kurullari hukuki analizi",
      "kayit_id": "VS-039",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Capar (Yildirim Beyazit Hukuk Derg.)",
      "orneklem_veya_hacim": "—",
      "raporlanan_metrik": "Kurul kararlarinin istisari niteligi ve usul bosluklari etkin korumayi sinirliyor",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025",
      "kapsam_ve_hedef": "Akademisyenler (AMS olcek gelistirme)",
      "kayit_id": "VS-040",
      "kaynak_rapor": "arastirmalar/turkiye-akademik-literatur-taramasi.md",
      "kurum_yazar": "Onder ve Cemaloglu (IJCER)",
      "orneklem_veya_hacim": "—",
      "raporlanan_metrik": "32 madde 6 boyut (siber mobbing dahil), toplam Cronbach alfa 0.95",
      "tur": "hakemli_makale",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025-2026",
      "kapsam_ve_hedef": "Turkiye yuksekogretim kurumlari ve ogretim elemanlari",
      "kayit_id": "VS-041",
      "kaynak_rapor": "arastirmalar/bibliyometrik-egilim-ve-acik-veri-analizi.md",
      "kurum_yazar": "YOK Yuksekogretim Istatistik Bulteni",
      "orneklem_veya_hacim": "208 kurum",
      "raporlanan_metrik": "189868 ogretim elemani; 75 vakif univ., 4 vakif MYO, 128-129 devlet univ.",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2025-2026",
      "kapsam_ve_hedef": "Acik ogretim haric ogrenci ve lisansustu dagilimi",
      "kayit_id": "VS-042",
      "kaynak_rapor": "arastirmalar/bibliyometrik-egilim-ve-acik-veri-analizi.md",
      "kurum_yazar": "YOK Yuksekogretim Istatistik Bulteni",
      "orneklem_veya_hacim": "6301434",
      "raporlanan_metrik": "On lisans 2532769, lisans 3348536, yuksek lisans 330464, doktora 89665",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2015-2025",
      "kapsam_ve_hedef": "Lisans mezunlari (baglam verisi)",
      "kayit_id": "VS-043",
      "kaynak_rapor": "arastirmalar/lisansustu-ve-arastirma-gorevlisi-raporu.md",
      "kurum_yazar": "TUIK Yuksekogretim Beyin Gocu",
      "orneklem_veya_hacim": "—",
      "raporlanan_metrik": "Genel oran %1.6 (2015) -> %2.2 (2025); BIT %7.0 (2025), MBG %15.0 (2024)",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    },
    {
      "donem": "2008-2026",
      "kapsam_ve_hedef": "AYM/Danistay/Yargitay/Uyusmazlik/KDK/TIHEK",
      "kayit_id": "VS-044",
      "kaynak_rapor": "veri-setleri/yargi_ictihat_veritabani.csv",
      "kurum_yazar": "akademik-ayna Ictihat Derlemesi",
      "orneklem_veya_hacim": "35 karar",
      "raporlanan_metrik": "22 yuksek yargi + 5 KDK + 8 TIHEK karari/dosyasi yapilandirilmis CSV'de",
      "tur": "resmi_istatistik",
      "url_durumu": "dogrulandi"
    }
  ]
};
