"""Regional engineering service pages (/hizmet-bolgeleri/ and /bolge/<slug>/).

Generates genuinely distinct, OSB- and industry-specific landing pages
without thin/doorway duplication.
"""

from __future__ import annotations

import html
import json
import urllib.parse
from typing import Dict, List


REGIONS: List[Dict[str, object]] = [
    {
        "slug": "adapazari-otomasyon-elektrik-pano",
        "city": "Adapazarı / Sakarya Merkez",
        "group": "sakarya",
        "title": "Adapazarı Otomasyon, PLC/SCADA ve Elektrik Panosu İmalatı | GKM Mühendislik",
        "h1": "Adapazarı Endüstriyel Otomasyon, PLC/SCADA ve Pano İmalatı",
        "meta_desc": "Adapazarı ve Sakarya 1. OSB tesisleri için PLC/SCADA yazılımı, özel makine otomasyonu, IEC 61439 ADP/MCC elektrik panosu imalatı ve 7/24 arıza desteği.",
        "osb_list": "Sakarya 1. OSB (Arifiye/Adapazarı), Hanlı Sanayi, Erenler Çarşı & Modern Sanayi",
        "sectors": "Otomotiv yan sanayi, makine imalatı, metal işleme, gıda paketleme",
        "hero_summary": "Adapazarı merkez ve Sakarya 1. OSB'deki üretim hatları için anahtar teslim PLC/SCADA yazılımı, servo eksen senkronizasyonu, harmonik filtreli kompanzasyon ve tip testli ADP/MCC pano çözümleri sunuyoruz.",
        "technical_scope": [
            ("Özel Makine & Hat Revizyonu (Retrofit)", "Adapazarı'ndaki eski röleli veya arızalı PLC'li pres, kesim ve konveyör hatlarını Siemens S7-1200/1500, Delta veya Beckhoff mimarisine taşıyoruz."),
            ("IEC 61439 Tip Testli Pano & Kompanzasyon", "Sakarya 1. OSB ve Erenler sanayi işletmelerinde reaktif güç cezalarını sıfırlayan SVC/harmonik filtreli kompanzasyon ve çekmeceli MCC panoları projelendiriyoruz."),
            ("Aynı Gün Saha Arıza & Bakım", "Adapazarı sanayi bölgelerine 35–45 dakikada ulaşarak VFD sürücü, sensör, haberleşme ve pano arızalarına yerinde müdahale ediyoruz."),
        ],
        "faq": [
            ("Adapazarı içinde acil makine ve pano arızasına ne kadar sürede geliyorsunuz?", "Geyve ve Adapazarı saha ekibimizle Sakarya Merkez, Erenler ve 1. OSB bölgelerine aynı gün yerinde müdahale sağlıyoruz."),
            ("Mevcut makinemizdeki eski PLC programını yedekleyip yeni sisteme aktarabilir misiniz?", "Evet; Siemens, Delta, Omron ve Schneider PLC/HMI projelerini sahada okuyup yeni nesil donanıma kesintisiz revize ediyoruz."),
        ],
        "pillars": [
            ("Adapazarı Otomasyon & Sakarya PLC/SCADA Rehberi", "/rehber/adapazari-otomasyon-sakarya-endustriyel-plc-scada-firmalari/"),
            ("Makine Otomasyonu & Servo Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("IEC 61439 Elektrik Panosu İmalatı", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
        ],
    },
    {
        "slug": "geyve-elektrikci-soguk-hava-otomasyonu",
        "city": "Geyve / Sakarya",
        "group": "sakarya",
        "title": "Geyve Elektrikçi, Makine Bakım ve Soğuk Hava Deposu Otomasyonu | GKM Elektrik",
        "h1": "Geyve Endüstriyel Elektrikçi, Soğuk Hava ve Kantar Otomasyonu",
        "meta_desc": "Geyve merkez ofisimizle soğuk hava deposu PLC/SCADA otomasyonu, tır kantarı tartım yazılımı, sanayi elektrik arıza ve makine bakım hizmetleri.",
        "osb_list": "Geyve Merkez, Alifuatpaşa, Karaçam Sanayi Hattı",
        "sectors": "Meyve-sebze soğuk hava depoları, tarım paketleme, lojistik kantarları, yerel sanayi",
        "hero_summary": "Gazi Süleyman Paşa Mah. Geyve merkezli mühendislik atölyemizden; meyve-sebze soğuk hava depoları için akıllı PLC/SCADA kontrolü, kantar otomasyonu ve aynı saat acil elektrikçi/makine bakım hizmeti veriyoruz.",
        "technical_scope": [
            ("Soğuk Hava Deposu PLC & Telefon Takip", "Geyve ve Alifuatpaşa soğuk hava tesislerinde kompresör kaskad kontrolü, akıllı defrost ve elektrik/sıcaklık kesintisi alarmı kuruyoruz."),
            ("Kantar & Paketleme Otomasyonu", "Hasat ve sevkiyat döneminde tır kantarlarının RS-232/TCP üzerinden bilgisayara fiş basması ve barkod entegrasyonunu sağlıyoruz."),
            ("Geyve Acil Sanayi & İşletme Elektrikçisi", "3 faz motor arızası, yıldız-üçgen/soft-starter pano değişimi, kompanzasyon bakımı ve makine sensör tamirini yerinde yapıyoruz."),
        ],
        "faq": [
            ("Geyve'deki soğuk hava depomuzun sıcaklık takibini telefondan izleyebilir miyiz?", "Evet, mevcut soğutma panonuza dokunmadan veya PLC revizyonuyla telefondan anlık sıcaklık, nem ve arıza bildirimi alabilirsiniz."),
            ("Geyve merkez ofisiniz nerede?", "Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya adresindeyiz."),
        ],
        "pillars": [
            ("Sakarya, Geyve & Adapazarı Elektrikçi / Bakım", "/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/"),
            ("Soğuk Hava Deposu PLC & SCADA Otomasyonu", "/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/"),
            ("Kantar & Tartım Otomasyonu Sistemi", "/rehber/kantar-ve-tartim-otomasyonu-terazi-barkod-yazici-entegrasyonu/"),
        ],
    },
    {
        "slug": "arifiye-makine-otomasyonu-plc-scada",
        "city": "Arifiye / Sakarya 1. OSB",
        "group": "sakarya",
        "title": "Arifiye & Sakarya 1. OSB Makine Otomasyonu, Servo ve PLC/SCADA | GKM",
        "h1": "Arifiye & Sakarya 1. OSB Özel Makine Otomasyonu ve Robot/Servo Sistemleri",
        "meta_desc": "Arifiye ve 1. OSB otomotiv yan sanayi, makine imalatçıları için EtherCAT/Profinet servo kontrolü, emniyet (Safety) PLC ve EPLAN pano projelendirme.",
        "osb_list": "Sakarya 1. OSB, Arifiye Organize Sanayi, Hanlı Lojistik & Üretim Bölgesi",
        "sectors": "Otomotiv yan sanayi, fikstür & özel makine imalatı, kaynak/montaj hatları",
        "hero_summary": "Arifiye ve Sakarya 1. OSB'deki OEM makine üreticileri ile otomotiv yan sanayi fabrikalarına çok eksenli servo senkronizasyon, CE emniyet (Safety) panosu ve yüksek hızlı PLC/HMI yazılımları geliştiriyoruz.",
        "technical_scope": [
            ("Çok Eksenli Servo & EtherCAT Hareket Kontrolü", "Boy kesme, uçan testere, etiketleme ve montaj makinelerinde milisaniye hassasiyetli senkronizasyon yazıyoruz."),
            ("CE & Emniyet (Safety) Pano Projelendirme", "Işık perdesi, acil stop emniyet rölesi ve Safety PLC entegrasyonuyla Avrupa ihracatına uygun makine panoları üretiyoruz."),
            ("OEE & Üretim Duruş İzleme (SCADA)", "Vardiya bazlı adet, çevrim süresi ve arıza nedeni raporlayan fabrika içi SCADA/MES ekranları kuruyoruz."),
        ],
        "faq": [
            ("İhraç edeceğimiz özel makine için EPLAN şema ve CE standartlı pano hazırlıyor musunuz?", "Evet, IEC 60204-1 makine emniyet standardına uygun EPLAN projesi, kablo etiketleme ve test raporuyla teslim ediyoruz."),
            ("Arifiye 1. OSB'de makine devreye alma için yerinde çalışıyor musunuz?", "Evet, pano imalatından saha kablajına ve operatör eğitimine kadar tüm devreye alma sürecini Arifiye'de yerinde yürütüyoruz."),
        ],
        "pillars": [
            ("Makine Otomasyonu, Servo & HMI Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("Beckhoff TwinCAT 3 & EtherCAT Hareket Kontrolü", "/rehber/beckhoff-twincat-3-ile-ethercat-cok-eksenli-hareket-kontrolu/"),
            ("IEC 61439 Elektrik Panosu İmalatı", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
        ],
    },
    {
        "slug": "hendek-osb-fabrika-otomasyon-pano-imalati",
        "city": "Hendek / Sakarya 2. OSB",
        "group": "sakarya",
        "title": "Hendek (Sakarya 2. OSB) Fabrika Otomasyonu, MCC Pano & SCADA | GKM",
        "h1": "Hendek OSB Fabrika Otomasyonu, Çekmeceli MCC Pano ve Enerji İzleme",
        "meta_desc": "Hendek 2. OSB gıda, ambalaj, tekstil ve ağır sanayi tesisleri için Form 4b çekmeceli MCC pano, harmonik kompanzasyon ve merkezi SCADA enerji izleme.",
        "osb_list": "Hendek 2. Organize Sanayi Bölgesi (2. OSB), Kargalıhanbaba Sanayi",
        "sectors": "Gıda & içecek fabrikaları, ambalaj, plastik enjeksiyon, tekstil, metal",
        "hero_summary": "Hendek 2. OSB'deki büyük ölçekli üretim tesisleri için kesintisiz güç dağıtımı (ADP/MCC), reaktif ceza önleyici enerji izleme SCADA'sı ve yüksek hızlı proses otomasyonu sunuyoruz.",
        "technical_scope": [
            ("ADP & Çekmeceli MCC Pano İmalatı", "24 saat çalışan gıda ve ambalaj fabrikalarında bakım kolaylığı sağlayan Form 3b/4b motor kontrol panoları üretiyoruz."),
            ("Trafo & Enerji Kalitesi İzleme (Modbus/MQTT)", "Tüm ana panolardaki analizörleri tek SCADA ekranında toplayıp demant aşımı ve reaktif sınır uyarıları veriyoruz."),
            ("Buhar, Kazan & Proses PLC Revizyonu", "Eski operatör panellerini modern HMI/SCADA sistemlerine yükselterek reçete ve alarm arşivlemesi sağlıyoruz."),
        ],
        "faq": [
            ("Hendek 2. OSB'deki fabrikamızda hafta sonu duruşunda pano değişimi yapabilir misiniz?", "Evet, yeni panoyu atölyemizde ön testleri yapılmış şekilde hazırlayıp hafta sonu planlı duruşta hızlı değişim gerçekleştiriyoruz."),
            ("Reaktif enerji cezalarını engellemek için uzaktan izleme kuruyor musunuz?", "Evet, enerji analizörlerinden canlı veri okuyup Telegram/e-posta/SCADA uyarısı üreten sistemler kuruyoruz."),
        ],
        "pillars": [
            ("Elektrik Panosu İmalatı (IEC 61439 / ADP / MCC)", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
            ("SCADA Sistemleri & Endüstriyel IoT İzleme", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
            ("Adapazarı & Sakarya PLC/SCADA Firmaları", "/rehber/adapazari-otomasyon-sakarya-endustriyel-plc-scada-firmalari/"),
        ],
    },
    {
        "slug": "ferizli-sogutma-makine-otomasyonu",
        "city": "Ferizli / Söğütlü OSB",
        "group": "sakarya",
        "title": "Ferizli OSB & Söğütlü Makine, Soğuk Hava ve Pano Otomasyonu | GKM",
        "h1": "Ferizli OSB & Söğütlü Endüstriyel Otomasyon ve Soğutma Kontrol Sistemleri",
        "meta_desc": "Ferizli ve Söğütlü OSB gıda, et-süt, soğuk hava ve metal tesisleri için HACCP uyumlu soğutma otomasyonu, PLC yazılımı ve endüstriyel elektrik panosu.",
        "osb_list": "Ferizli Organize Sanayi Bölgesi, Söğütlü 3. OSB",
        "sectors": "Et-süt ve gıda işleme, soğuk zincir depoları, metal ve makine imalatı",
        "hero_summary": "Ferizli ve Söğütlü OSB'deki gıda işleme, soğuk hava deposu ve makine fabrikalarına HACCP kayıtlı sıcaklık otomasyonu, VFD hız kontrol panoları ve PLC tabanlı hat senkronizasyonu sağlıyoruz.",
        "technical_scope": [
            ("HACCP Uyumlu Soğuk Oda & Şoklama SCADA", "Gıda ve et-süt tesislerinde oda sıcaklıklarını 1 dakikalık periyotlarla loglayıp denetime hazır PDF/Excel raporları üretiyoruz."),
            ("VFD Fan & Kompresör Enerji Optimizasyonu", "Soğutma gruplarında sabit devir yerine basınç/sıcaklığa göre invertör kontrolü ile %25'e varan elektrik tasarrufu sağlıyoruz."),
            ("Üretim Hattı Konveyör & Dolum PLC", "Gıda dolum, paketleme ve etiketleme hatlarında sensör/tartım entegrasyonlu PLC yazılımları geliştiriyoruz."),
        ],
        "faq": [
            ("Ferizli OSB'deki mevcut mekanik termostatlı soğuk odalarımızı PLC'ye çevirebilir misiniz?", "Evet, kompresör ve evaporatör fanlarını mevcut tesisatı bozmadan akıllı PLC + dokunmatik HMI panoya dönüştürüyoruz."),
            ("Söğütlü OSB'de makine arıza desteği veriyor musunuz?", "Evet, Söğütlü ve Ferizli bölgelerine aynı gün teknik servis ekibimizle ulaşıyoruz."),
        ],
        "pillars": [
            ("Soğuk Hava Deposu PLC & SCADA Otomasyonu", "/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/"),
            ("Makine Otomasyonu & Servo Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("Sakarya Elektrikçi & Makine Bakım", "/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/"),
        ],
    },
    {
        "slug": "pamukova-soguk-hava-kantar-otomasyonu",
        "city": "Pamukova / Sakarya",
        "group": "sakarya",
        "title": "Pamukova Soğuk Hava Otomasyonu, Kantar Yazılımı & Elektrikçi | GKM",
        "h1": "Pamukova Soğuk Hava Deposu, Tır Kantarı ve Sanayi Elektrik Hizmetleri",
        "meta_desc": "Pamukova soğuk hava depoları, tarım/meyve paketleme tesisleri ve tır kantarları için PLC/SCADA otomasyonu, kantar tartım yazılımı ve acil elektrikçi.",
        "osb_list": "Pamukova Merkez, Mekece & D-650 Sanayi/Depo Hattı",
        "sectors": "Meyve-sebze soğuk hava depoları, boylama/paketleme tesisleri, tır kantarları",
        "hero_summary": "Pamukova'daki soğuk hava depoları ve meyve boylama-paketleme tesisleri için uzaktan sıcaklık izleme, elektrik kesintisi uyarı sistemleri ve tır kantarı fiş/barkod otomasyonu kuruyoruz.",
        "technical_scope": [
            ("Meyve Deposu Nem & Sıcaklık SCADA", "Ayva, üzüm ve sebze depolarında ürün firesini azaltan hassas nem/defrost ve uzaktan mobil takip sistemleri kuruyoruz."),
            ("Tır Kantarı & Tartım Otomasyonu", "İndikatörden RS-232/TCP seri portla anlık kilo okuyup plaka, firma, fiş basımı ve stok raporu üreten masaüstü yazılımlar geliştiriyoruz."),
            ("Boylama Makinesi & Pano Bakımı", "Sezon öncesi ve sezon içi hız kontrol (invertör), sensör ve güç panosu bakımlarını hızlıca tamamlıyoruz."),
        ],
        "faq": [
            ("Pamukova'da Geyve'ye çok yakın olmanız ne avantaj sağlıyor?", "Geyve merkez atölyemiz Pamukova'ya 15 dakika mesafededir; sezon ortasındaki acil soğutma, kantar veya pano arızalarına anında müdahale ederiz."),
            ("Eski kantar indikatörümüze bilgisayar ve yazıcı bağlayabilir misiniz?", "Evet, RS-232 veya Ethernet çıkışı olan neredeyse tüm endüstriyel tartı indikatörlerini kendi kantar yazılımımıza entegre ediyoruz."),
        ],
        "pillars": [
            ("Kantar & Tartım Otomasyonu Sistemi", "/rehber/kantar-ve-tartim-otomasyonu-terazi-barkod-yazici-entegrasyonu/"),
            ("Soğuk Hava Deposu PLC & SCADA Otomasyonu", "/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/"),
            ("Sakarya, Geyve & Adapazarı Elektrikçi / Bakım", "/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/"),
        ],
    },
    {
        "slug": "kocaeli-gebze-plc-scada-pano-imalati",
        "city": "Kocaeli / Gebze / Dilovası",
        "group": "bolge",
        "title": "Kocaeli & Gebze PLC/SCADA Sistemleri, Makine Otomasyonu ve Pano İmalatı | GKM",
        "h1": "Kocaeli, Gebze (GOSB) & Dilovası PLC/SCADA ve Tip Testli Pano İmalatı",
        "meta_desc": "Kocaeli, Gebze OSB (GOSB), İMES ve Dilovası fabrikaları için SCADA sistemleri, makine otomasyonu, IEC 61439 pano imalatı ve saha devreye alma.",
        "osb_list": "Gebze OSB (GOSB), TOSB Otomotiv, İMES Dilovası, Makine İhtisas OSB, İzmit Alikahya",
        "sectors": "Otomotiv, kimya/boya, lojistik, metal, özel makine imalatı",
        "hero_summary": "Kocaeli, Gebze ve Dilovası sanayi koridorundaki fabrikalara yüksek güvenlikli PLC/SCADA sistemleri, IEC 61439 ADP/MCC elektrik panosu imalatı ve yerinde makine revizyon hizmeti veriyoruz.",
        "technical_scope": [
            ("Gebze & Dilovası SCADA / IIoT Sistemleri", "Çoklu üretim hatlarını ve enerji analizörlerini tek merkezde birleştiren WinCC, Ignition, Web-SCADA ve MQTT çözümleri kuruyoruz."),
            ("Tip Testli ADP & MCC Pano İmalatı", "EPLAN projelendirme, Schneider/Siemens/ABB şalt montajı ve faturalı test belgeleriyle Gebze OSB şantiyelerine teslimat yapıyoruz."),
            ("Endüstriyel Arıza & Makine Bakım Desteği", "İzmit–Gebze hattındaki fabrikalarda planlı revizyon ve acil otomasyon/sürücü arızalarına saha ekibimizle destek veriyoruz."),
        ],
        "faq": [
            ("Gebze ve Dilovası OSB'lere yerinde keşif ve devreye alma yapıyor musunuz?", "Evet, Sakarya merkezimizden Kocaeli/Gebze sanayi hattına doğrudan keşif, pano montajı ve PLC/SCADA devreye alma hizmeti sunuyoruz."),
            ("Mevcut Siemens S7-300/400 sistemimizi S7-1500'e yükseltebilir misiniz?", "Evet, mevcut IO listesini bozmadan hızlı adaptasyon ve minimum duruş süresiyle PLC migrasyonu yapıyoruz."),
        ],
        "pillars": [
            ("SCADA Sistemleri & Endüstriyel IoT İzleme", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
            ("Elektrik Panosu İmalatı (IEC 61439 / ADP / MCC)", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
            ("Makine Bakımcı & Endüstriyel Elektrikçi", "/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/"),
        ],
    },
    {
        "slug": "duzce-tekstil-boyahane-otomasyonu",
        "city": "Düzce OSB",
        "group": "bolge",
        "title": "Düzce Tekstil Boyahane Otomasyonu, SCADA & Fabrika Takip Yazılımı | GKM",
        "h1": "Düzce OSB Tekstil Boyahane Takip Sistemi, PLC/SCADA ve Pano Çözümleri",
        "meta_desc": "Düzce 1. OSB ve Gümüşova tekstil boyahaneleri için refakat kartı/reçete takip yazılımı, kazan otomasyonu, enerji izleme ve elektrik panosu imalatı.",
        "osb_list": "Düzce 1. OSB (Beyköy), Düzce 2. OSB, Gümüşova OSB",
        "sectors": "Tekstil boyahane, kumaş terbiye, iplik, ahşap/mobilya ve otomotiv yan sanayi",
        "hero_summary": "Düzce'deki tekstil boyahaneleri ve sanayi tesisleri için özel geliştirdiğimiz boyahane refakat kartı & reçete takip yazılımı, boya makinesi PLC revizyonu ve buhar/enerji SCADA sistemleri kuruyoruz.",
        "technical_scope": [
            ("Tekstil Boyahane Üretim & Refakat Kartı Yazılımı", "Parti takibi, reçete adımları, makine doluluk durumu ve vardiya verimliliğini gerçek zamanlı izleyen özel fabrika yazılımı sunuyoruz."),
            ("Ram, Boya Kazanı & Kurutma PLC Otomasyonu", "Sıcaklık rampası, seviye, pompa ve VFD kontrolünü hassaslaştırarak boya tekrarını (re-dye) ve enerji israfını azaltıyoruz."),
            ("Nemli/Korozif Ortama Uygun IP65 Pano İmalatı", "Boyahane şartlarına dayanıklı paslanmaz veya sızdırmaz MCC ve kumanda panoları üretiyoruz."),
        ],
        "faq": [
            ("Düzce'deki boyahanemizde farklı marka makineleri tek yazılımda toplayabilir miyiz?", "Evet, refakat kartı ve veri toplama yazılımımız barkod/PLC üzerinden tüm kazan ve ram makinelerini tek ekranda birleştirir."),
            ("Düzce OSB'ye saha servisi ve kurulum süreniz nedir?", "Sakarya'ya komşu olan Düzce OSB'ye 1 saat içinde ulaşarak yerinde keşif ve devreye alma yapıyoruz."),
        ],
        "pillars": [
            ("Tekstil Boyahane Üretim Takip & Refakat Kartı Sistemi", "/rehber/tekstil-boyahane-uretim-takip-yazilimi-refakat-karti-recete-sistemi/"),
            ("Boyahane Otomasyonu & MES / SCADA", "/rehber/boyahane-otomasyonu-ve-boyahane-takip-programi-mes-scada/"),
            ("Elektrik Panosu İmalatı (IEC 61439)", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
        ],
    },
    {
        "slug": "bolu-soguk-hava-tekstil-otomasyonu",
        "city": "Bolu OSB & Gerede",
        "group": "bolge",
        "title": "Bolu Soğuk Hava Deposu Otomasyonu, Tekstil & Fabrika SCADA | GKM",
        "h1": "Bolu OSB & Gerede Soğuk Hava, Tekstil Boyahane ve Fabrika Otomasyonu",
        "meta_desc": "Bolu Merkez OSB ve Gerede tesisleri için kanatlı/gıda soğuk hava otomasyonu, tekstil/deri boyahane takip sistemi ve PLC/SCADA pano çözümleri.",
        "osb_list": "Bolu Karma & Tekstil OSB, Gerede OSB, Yeniçağa Sanayi",
        "sectors": "Kanatlı/gıda soğuk hava depoları, tekstil boyahane, deri işleme, ormancılık",
        "hero_summary": "Bolu ve Gerede'deki gıda soğuk hava depoları, şoklama tesisleri ve tekstil/deri fabrikaları için yüksek enerji tasarruflu PLC/SCADA otomasyonu, HACCP loglama ve tip testli pano imalatı gerçekleştiriyoruz.",
        "technical_scope": [
            ("Gıda & Kanatlı Soğuk Zincir SCADA", "Bolu'nun büyük soğuk depolarında kompresör kaskad yönetimi, defrost optimizasyonu ve 7/24 uzaktan alarm takibi sağlıyoruz."),
            ("Tekstil & Proses Reçete Otomasyonu", "Boya ve yıkama proseslerinde sıcaklık/süre/kimyasal dozajlamayı PLC + SCADA ile tam otomatik hale getiriyoruz."),
            ("Enerji & Kompanzasyon Panosu Revizyonu", "Ağır sanayi ve soğutma gruplarının yoğun çektiği reaktif yükleri harmonik filtreli panolarla dengeliyoruz."),
        ],
        "faq": [
            ("Bolu'daki birden fazla soğuk hava depomuzu tek merkezden izleyebilir miyiz?", "Evet, MQTT/VPN tabanlı merkezi SCADA ile farklı lokasyonlardaki tüm depoları tek web/masaüstü ekrandan yönetebilirsiniz."),
            ("Gerede OSB için keşif hizmeti veriyor musunuz?", "Evet, Bolu ve Gerede OSB tesisleri için yerinde keşif, projelendirme ve devreye alma hizmeti sunuyoruz."),
        ],
        "pillars": [
            ("Soğuk Hava Deposu PLC & SCADA Otomasyonu", "/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/"),
            ("Tekstil Boyahane Üretim Takip Yazılımı", "/rehber/tekstil-boyahane-uretim-takip-yazilimi-refakat-karti-recete-sistemi/"),
            ("SCADA Sistemleri & Endüstriyel IoT", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
        ],
    },
    {
        "slug": "bursa-makine-otomasyonu-servo-plc",
        "city": "Bursa (DOSAB / NOSAB)",
        "group": "bolge",
        "title": "Bursa Makine Otomasyonu, Servo/PLC Yazılımı ve Pano İmalatı | GKM",
        "h1": "Bursa (DOSAB, NOSAB, Nilüfer) Makine Otomasyonu ve Tekstil/Otomotiv PLC",
        "meta_desc": "Bursa DOSAB, NOSAB ve Nilüfer OSB makine imalatçıları ve tekstil fabrikaları için servo/PLC yazılımı, boyahane otomasyonu ve seri pano imalatı.",
        "osb_list": "DOSAB (Demirtaş), NOSAB (Nilüfer), Bursa OSB, Kayapa & Hasanağa OSB",
        "sectors": "Özel makine imalatı, otomotiv yan sanayi, tekstil & boyahane, ambalaj",
        "hero_summary": "Bursa'daki makine imalatçılarına (OEM) seri/proje bazlı elektrik panosu, çok eksenli servo PLC yazılımı ve tekstil boyahane fabrikalarına üretim takip/SCADA çözümleri sunuyoruz.",
        "technical_scope": [
            ("OEM Makine İmalatçıları İçin Partnerlik", "Bursa'daki makine üreticilerinin tekrarlı makineleri için standartlaştırılmış EPLAN proje, pano montajı ve TIA Portal / TwinCAT yazılımı üretiyoruz."),
            ("Tekstil Boyahane & Terbiye Otomasyonu", "DOSAB ve Kestel tekstil tesislerine refakat kartlı üretim takip ve kazan SCADA sistemleri entegre ediyoruz."),
            ("SCADA & Uzaktan Servis VPN Altyapısı", "Müşterilerinize sattığınız makineler için uzaktan PLC bağlanma ve arıza teşhis altyapısı kuruyoruz."),
        ],
        "faq": [
            ("Bursa'daki makine imalatımız için fason/partner olarak pano + yazılım desteği veriyor musunuz?", "Evet, makinenizin mekanik tasarımı sizden; EPLAN şema, pano imalatı ve PLC/HMI yazılımı anahtar teslim bizden olacak şekilde çalışıyoruz."),
            ("Bursa'ya pano sevkiyatı ve devreye alma nasıl ilerliyor?", "Pano imalatı ve ön testleri tamamlandıktan sonra Bursa OSB'deki tesisinize getirip sahada devreye alıyoruz."),
        ],
        "pillars": [
            ("Makine Otomasyonu, Servo & HMI Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("Boyahane Otomasyonu & Takip Programı", "/rehber/boyahane-otomasyonu-ve-boyahane-takip-programi-mes-scada/"),
            ("IEC 61439 Elektrik Panosu İmalatı", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
        ],
    },
    {
        "slug": "istanbul-anadolu-tuzla-otomasyon-pano",
        "city": "İstanbul Anadolu / Tuzla",
        "group": "bolge",
        "title": "İstanbul Anadolu & Tuzla OSB Otomasyon, SCADA ve Pano İmalatı | GKM",
        "h1": "İstanbul Anadolu Yakası, Tuzla & Dudullu/İMES Otomasyon ve Pano İmalatı",
        "meta_desc": "İstanbul Tuzla OSB, Birlik OSB, İMES ve Dudullu sanayi bölgeleri için özel makine otomasyonu, SCADA izleme ve IEC 61439 elektrik panosu imalatı.",
        "osb_list": "Tuzla OSB (İTOSB), İstanbul Anadolu Yakası OSB, Birlik OSB, Dudullu/İMES",
        "sectors": "Makine imalatı, lojistik & soğuk depo, kimya, gıda, savunma/havacılık yan sanayi",
        "hero_summary": "İstanbul Anadolu Yakası'ndaki Tuzla, İMES ve Dudullu sanayi bölgelerine rekabetçi mühendislik maliyetleriyle IEC 61439 pano imalatı, makine otomasyonu ve uzaktan SCADA izleme sistemleri sunuyoruz.",
        "technical_scope": [
            ("Maliyet-Etkin Tip Testli Pano İmalatı", "İstanbul içi projelerde aynı Siemens/Schneider/ABB kalitesini Sakarya üretim avantajımızla daha hızlı ve ekonomik teslim ediyoruz."),
            ("Özel Makine & Paketleme Hattı PLC/Servo", "Tuzla ve İMES'teki makine üreticilerine reçeteli HMI, barkod okuyucu ve servo senkronizasyon yazılımları geliştiriyoruz."),
            ("Soğuk Depo & Enerji İzleme SCADA", "Anadolu Yakası lojistik merkezleri için çok şubeli sıcaklık, jeneratör ve enerji kalitesi izleme kuruyoruz."),
        ],
        "faq": [
            ("İstanbul Tuzla ve Dudullu'ya aynı gün keşif yapıyor musunuz?", "Evet, Geyve/Sakarya merkezimiz Tuzla OSB'ye otoyol üzerinden yaklaşık 75 dakika mesafededir; düzenli saha desteği veriyoruz."),
            ("Sadece pano imalatı mı yapıyorsunuz yoksa PLC yazılımı dahil mi?", "İsteğe bağlı olarak sadece EPLAN projeli pano imalatı veya komple PLC/HMI/SCADA yazılımı + devreye alma şeklinde çalışıyoruz."),
        ],
        "pillars": [
            ("Elektrik Panosu İmalatı (IEC 61439 / ADP / MCC)", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
            ("Makine Otomasyonu & Servo Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("SCADA Sistemleri & Endüstriyel IoT", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
        ],
    },
    {
        "slug": "bilecik-bozuyuk-fabrika-otomasyon-pano",
        "city": "Bilecik / Bozüyük OSB",
        "group": "bolge",
        "title": "Bilecik & Bozüyük OSB Fabrika Otomasyonu, MCC Pano ve Kantar | GKM",
        "h1": "Bilecik & Bozüyük OSB Ağır Sanayi Pano İmalatı, Kantar ve SCADA",
        "meta_desc": "Bilecik ve Bozüyük OSB seramik, mermer, maden ve gıda tesisleri için ağır hizmet MCC panosu, kantar tartım otomasyonu ve PLC/SCADA sistemleri.",
        "osb_list": "Bilecik 1. OSB, Bozüyük OSB, Osmaneli Sanayi Bölgesi",
        "sectors": "Seramik, mermer & taş kırma, maden/beton santrali, gıda ve metal",
        "hero_summary": "Sakarya-Geyve hattının hemen güneyindeki Bilecik, Osmaneli ve Bozüyük OSB tesislerine tozlu/ağır saha şartlarına dayanıklı MCC panolar, kantar otomasyonu ve konveyör/bunker PLC sistemleri kuruyoruz.",
        "technical_scope": [
            ("Tozlu Saha & Ağır Hizmet MCC Panoları", "Mermer, kırma-eleme ve seramik fabrikaları için IP54/IP65 toz sızdırmaz soğutmalı soft-starter/VFD panoları üretiyoruz."),
            ("Kantar & Sevkiyat Tartım Otomasyonu", "Maden, beton ve tarım tesislerindeki tır kantarlarını barkod/kamera/fiş ve stok yazılımıyla otomatikleştiriyoruz."),
            ("Bant Konveyör & Silo Seviye PLC Kontrolü", "Otomatik dolum, akım koruma ve arıza kilitlemeli tesis kontrol yazılımları geliştiriyoruz."),
        ],
        "faq": [
            ("Osmaneli ve Bilecik OSB'ye servis mesafeniz ne kadar?", "Geyve merkezimiz Osmaneli'ne 25 dakika, Bilecik merkeze yaklaşık 45 dakika uzaklıktadır."),
            ("Mevcut kırma-eleme veya beton santrali panomuzu yenileyebilir misiniz?", "Evet, tesisin kablajını düzenleyip PLC + dokunmatik ekranlı modern kontrol panosuna çeviriyoruz."),
        ],
        "pillars": [
            ("Kantar & Tartım Otomasyonu Sistemi", "/rehber/kantar-ve-tartim-otomasyonu-terazi-barkod-yazici-entegrasyonu/"),
            ("Elektrik Panosu İmalatı (IEC 61439 / MCC)", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
            ("SCADA Sistemleri & Endüstriyel IoT", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
        ],
    },
    {
        "slug": "tekirdag-corlu-cerkezkoy-otomasyon",
        "city": "Tekirdağ / Çorlu / Çerkezköy",
        "group": "bolge",
        "title": "Tekirdağ, Çorlu & Çerkezköy OSB Tekstil, Makine ve SCADA Otomasyonu | GKM",
        "h1": "Çorlu & Çerkezköy OSB Tekstil Boyahane, Makine ve Enerji SCADA Sistemleri",
        "meta_desc": "Tekirdağ, Çorlu, Çerkezköy ve Ergene OSB fabrikaları için tekstil boyahane takip yazılımı, özel makine otomasyonu, SCADA ve tip testli pano imalatı.",
        "osb_list": "Çerkezköy OSB, Çorlu Deri & Karma OSB, Ergene Velimeşe OSB",
        "sectors": "Tekstil boyahane & terbiye, ilaç/kimya, ambalaj makineleri, metal",
        "hero_summary": "Trakya sanayisinin kalbi Çorlu, Çerkezköy ve Ergene OSB'deki tekstil boyahanelerine özel üretim/reçete takip yazılımı, PLC/SCADA otomasyonu ve fabrika enerji izleme çözümleri sunuyoruz.",
        "technical_scope": [
            ("Tekstil Boyahane Takip & MES Yazılımı", "Ergene ve Çorlu boyahanelerinde refakat kartı, kazan reçetesi, fire analizi ve anlık sipariş durumu sunan yazılımımızı kuruyoruz."),
            ("Enerji İzleme & Harmonik Kompanzasyon", "Yoğun motor ve ısıtıcı yükü olan Trakya fabrikalarında reaktif ceza riskini ortadan kaldıran SCADA izleme kuruyoruz."),
            ("Makine & Hat Otomasyon Projeleri", "Ambalaj ve tekstil makineleri için servo/VFD sürücülü PLC kontrol panoları tasarlayıp devreye alıyoruz."),
        ],
        "faq": [
            ("Çorlu ve Çerkezköy'deki fabrikamız için uzaktan ve yerinde kurulum yapıyor musunuz?", "Evet, pano ve yazılım hazırlığını tamamlayıp Çorlu/Çerkezköy OSB sahasında ekibimizle kurulum ve eğitim veriyoruz."),
            ("Boyahane takip yazılımınız mevcut ERP veya muhasebe programıyla konuşabilir mi?", "Evet, Excel/CSV veya API üzerinden sipariş ve stok entegrasyonu sağlanabilmektedir."),
        ],
        "pillars": [
            ("Boyahane Otomasyonu & Takip Programı", "/rehber/boyahane-otomasyonu-ve-boyahane-takip-programi-mes-scada/"),
            ("Tekstil Boyahane Üretim Takip Yazılımı", "/rehber/tekstil-boyahane-uretim-takip-yazilimi-refakat-karti-recete-sistemi/"),
            ("SCADA Sistemleri & Endüstriyel IoT", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
        ],
    },
    {
        "slug": "eskisehir-osb-makine-scada-otomasyonu",
        "city": "Eskişehir OSB",
        "group": "bolge",
        "title": "Eskişehir OSB Makine Otomasyonu, PLC/SCADA ve Pano İmalatı | GKM",
        "h1": "Eskişehir OSB Endüstriyel Makine Otomasyonu, SCADA ve Tip Testli Pano",
        "meta_desc": "Eskişehir Organize Sanayi Bölgesi beyaz eşya yan sanayi, makine imalatı ve gıda tesisleri için PLC/SCADA yazılımı, servo kontrol ve elektrik panosu.",
        "osb_list": "Eskişehir Organize Sanayi Bölgesi (EOSB), Hasanbey Lojistik Merkezi",
        "sectors": "Beyaz eşya yan sanayi, havacılık/raylı sistem tedarik, makine, gıda & soğutma",
        "hero_summary": "Eskişehir OSB'deki makine üreticileri ve beyaz eşya yan sanayi fabrikaları için yüksek hassasiyetli PLC/servo kontrol yazılımları, IIoT üretim izleme ve IEC 61439 elektrik panosu imalatı gerçekleştiriyoruz.",
        "technical_scope": [
            ("Özel Makine & Pres Otomasyonu", "Eskişehir'deki metal şekillendirme, kalıp ve montaj makineleri için yüksek hızlı PLC + emniyet (safety) kontrol panoları kuruyoruz."),
            ("Soğuk Depo & Gıda Tesisi SCADA", "Gıda ve lojistik depolarında merkezi sıcaklık izleme, alarm ve HACCP raporlama sistemleri devreye alıyoruz."),
            ("Tip Testli Dağıtım & MCC Panoları", "EOSB tesisleri için EPLAN projeli, test raporlu ve uzun ömürlü şalt panoları üretiyoruz."),
        ],
        "faq": [
            ("Eskişehir OSB'deki makinemiz için sadece PLC/HMI yazılım revizyonu alabilir miyiz?", "Evet, mevcut elektrik panonuz sağlamsa yerinde veya uzaktan yazılım revizyonu ve operatör ekranı yenilemesi yapıyoruz."),
            ("Eskişehir'e keşif ve devreye alma süresi nedir?", "Sakarya'dan Eskişehir OSB'ye yaklaşık 1 saat 45 dakikada ulaşarak planlı keşif ve kurulum gerçekleştiriyoruz."),
        ],
        "pillars": [
            ("Makine Otomasyonu, Servo & HMI Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("SCADA Sistemleri & Endüstriyel IoT İzleme", "/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/"),
            ("IEC 61439 Elektrik Panosu İmalatı", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
        ],
    },
]


def _render_head(site_url: str, title: str, desc: str, canonical: str, schema_json: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="tr" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(title)}</title>
    <meta name="description" content="{html.escape(desc)}">
    <link rel="icon" href="{site_url}/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="192x192" href="{site_url}/assets/favicon-192.png">
    <link rel="icon" type="image/png" sizes="96x96" href="{site_url}/assets/favicon-96.png">
    <link rel="icon" type="image/png" sizes="48x48" href="{site_url}/assets/favicon-48.png">
    <link rel="apple-touch-icon" href="{site_url}/assets/apple-touch-icon.png">
    <link rel="canonical" href="{canonical}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{html.escape(title)}">
    <meta property="og:description" content="{html.escape(desc)}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{site_url}/assets/hero_plc.jpg">
    <meta name="twitter:card" content="summary_large_image">
    <script type="application/ld+json">{schema_json}</script>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
        body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    </style>
</head>"""


def generate_regions_hub_page(
    site_url: str,
    main_website: str,
    whatsapp_phone: str,
    phone_display: str,
    header_html: str,
    footer_html: str,
) -> str:
    """Build /hizmet-bolgeleri/ hub page listing all 14 industrial service regions."""
    canonical = f"{site_url}/hizmet-bolgeleri/"
    title = "Hizmet Bölgelerimiz: Sakarya, Marmara & Batı Karadeniz OSB Otomasyon | GKM"
    desc = "GKM Elektrik & Mühendislik hizmet bölgeleri: Adapazarı, Geyve, Arifiye, Hendek, Kocaeli/Gebze, Düzce, Bolu, Bursa, İstanbul Tuzla, Bilecik, Çorlu ve Eskişehir OSB otomasyon çözümleri."

    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "description": desc,
        "url": canonical,
        "isPartOf": {"@type": "WebSite", "url": site_url},
        "provider": {
            "@type": "LocalBusiness",
            "name": "GKM Elektrik & Mühendislik Otomasyon Sistemleri",
            "url": site_url,
            "sameAs": [main_website],
            "telephone": "+905377029954",
        },
    }

    sakarya_cards = []
    bolge_cards = []
    for r in REGIONS:
        card = f"""
        <a href="{site_url}/bolge/{r['slug']}/" class="group bg-white rounded-2xl border border-slate-200 hover:border-sky-500 p-6 shadow-sm hover:shadow-md transition flex flex-col justify-between">
            <div>
                <div class="flex items-center justify-between gap-2 mb-3">
                    <span class="text-[11px] font-extrabold uppercase tracking-wider px-2.5 py-1 rounded-full bg-sky-50 text-sky-700 border border-sky-200">{html.escape(str(r['city']))}</span>
                    <span class="text-sky-600 font-bold text-sm group-hover:translate-x-1 transition">➔</span>
                </div>
                <h3 class="text-lg font-black text-slate-900 group-hover:text-sky-700 transition mb-2">{html.escape(str(r['h1']))}</h3>
                <p class="text-xs text-slate-600 leading-relaxed mb-3"><strong>OSB / Bölge:</strong> {html.escape(str(r['osb_list']))}</p>
                <p class="text-xs text-slate-500 leading-relaxed"><strong>Sektörler:</strong> {html.escape(str(r['sectors']))}</p>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-100 text-xs font-bold text-sky-700">Bölge Çözümlerini İncele ➔</div>
        </a>"""
        if r["group"] == "sakarya":
            sakarya_cards.append(card)
        else:
            bolge_cards.append(card)

    wa_link = f"https://wa.me/{whatsapp_phone}?text={urllib.parse.quote('Merhaba GKM Elektrik, tesisimiz için keşif ve otomasyon teklifi almak istiyoruz.')}"

    head = _render_head(site_url, title, desc, canonical, json.dumps(schema, ensure_ascii=False))
    return f"""{head}
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col justify-between">
    {header_html}
    <main class="flex-1">
        <section class="bg-[#001c30] text-white py-14 px-4 sm:px-6 border-b border-sky-900/50">
            <div class="max-w-6xl mx-auto">
                <div class="text-xs font-bold text-sky-400 uppercase tracking-wider mb-3">📍 Sakarya Merkezli Saha &amp; Türkiye Geneli Projelendirme</div>
                <h1 class="text-3xl sm:text-5xl font-black tracking-tight mb-4">Endüstriyel Otomasyon &amp; Pano Hizmet Bölgelerimiz</h1>
                <p class="text-slate-300 text-base sm:text-lg max-w-3xl leading-relaxed mb-7">
                    Geyve/Sakarya merkez atölyemizden; Sakarya'nın tüm organize sanayi bölgelerine aynı gün, Marmara ve Batı Karadeniz sanayi koridoruna ise planlı keşif, tip testli pano imalatı ve PLC/SCADA devreye alma hizmeti veriyoruz.
                </p>
                <div class="flex flex-wrap gap-3">
                    <a href="tel:{whatsapp_phone}" class="bg-sky-600 hover:bg-sky-500 text-white font-bold text-sm px-5 py-3 rounded-xl transition">📞 {phone_display} — Hemen Ara</a>
                    <a href="{wa_link}" target="_blank" rel="noopener" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-sm px-5 py-3 rounded-xl transition">💬 WhatsApp'tan Keşif İste</a>
                </div>
            </div>
        </section>

        <section class="max-w-6xl mx-auto px-4 sm:px-6 py-12 space-y-12">
            <div>
                <h2 class="text-2xl font-black text-slate-950 mb-2">Sakarya Merkez &amp; İlçeler (Aynı Gün Saha Desteği)</h2>
                <p class="text-sm text-slate-600 mb-6">Adapazarı, 1. OSB, Hendek 2. OSB, Ferizli, Geyve ve Pamukova sanayi tesisleri.</p>
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                    {''.join(sakarya_cards)}
                </div>
            </div>

            <div>
                <h2 class="text-2xl font-black text-slate-950 mb-2">Marmara, Batı Karadeniz &amp; İç Anadolu Sanayi Koridoru</h2>
                <p class="text-sm text-slate-600 mb-6">Kocaeli/Gebze, Düzce, Bolu, Bursa, İstanbul Tuzla, Bilecik, Tekirdağ/Çorlu ve Eskişehir OSB.</p>
                <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                    {''.join(bolge_cards)}
                </div>
            </div>
        </section>
    </main>
    {footer_html}
</body>
</html>"""


def generate_region_detail_page(
    region: Dict[str, object],
    site_url: str,
    main_website: str,
    whatsapp_phone: str,
    phone_display: str,
    header_html: str,
    footer_html: str,
) -> str:
    """Build an individual /bolge/<slug>/ landing page with local OSB/industry context."""
    slug = str(region["slug"])
    city = str(region["city"])
    title = str(region["title"])
    h1 = str(region["h1"])
    desc = str(region["meta_desc"])
    canonical = f"{site_url}/bolge/{slug}/"

    faq_items = region["faq"]
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": h1,
            "description": desc,
            "url": canonical,
            "areaServed": {"@type": "Place", "name": city},
            "provider": {
                "@type": "LocalBusiness",
                "name": "GKM Elektrik & Mühendislik Otomasyon Sistemleri",
                "url": site_url,
                "sameAs": [main_website],
                "telephone": "+905377029954",
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2",
                    "addressLocality": "Geyve",
                    "addressRegion": "Sakarya",
                    "postalCode": "54700",
                    "addressCountry": "TR",
                },
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": f"{site_url}/"},
                {"@type": "ListItem", "position": 2, "name": "Hizmet Bölgeleri", "item": f"{site_url}/hizmet-bolgeleri/"},
                {"@type": "ListItem", "position": 3, "name": city, "item": canonical},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a},
                }
                for q, a in faq_items  # type: ignore[misc]
            ],
        },
    ]

    scope_html = "".join(
        f"""<div class="bg-white rounded-2xl border border-slate-200 p-6 shadow-sm">
            <h2 class="text-lg font-black text-slate-900 mb-2">{html.escape(stitle)}</h2>
            <p class="text-sm text-slate-600 leading-relaxed">{html.escape(sdesc)}</p>
        </div>"""
        for stitle, sdesc in region["technical_scope"]  # type: ignore[misc]
    )

    faq_html = "".join(
        f"""<div class="bg-white rounded-2xl border border-slate-200 p-5">
            <h3 class="font-bold text-slate-900 text-sm mb-1.5">{html.escape(q)}</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">{html.escape(a)}</p>
        </div>"""
        for q, a in faq_items  # type: ignore[misc]
    )

    pillars_html = "".join(
        f"""<a href="{site_url}{purl}" class="flex items-center justify-between bg-slate-50 hover:bg-sky-50 border border-slate-200 hover:border-sky-400 rounded-xl px-4 py-3 text-sm font-bold text-slate-800 hover:text-sky-800 transition">
            <span>{html.escape(ptitle)}</span>
            <span class="text-sky-600">➔</span>
        </a>"""
        for ptitle, purl in region["pillars"]  # type: ignore[misc]
    )

    other_regions_html = "".join(
        f'<a href="{site_url}/bolge/{r["slug"]}/" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-sky-100 text-slate-700 hover:text-sky-800 transition">{html.escape(str(r["city"]))}</a>'
        for r in REGIONS
        if r["slug"] != slug
    )

    wa_link = f"https://wa.me/{whatsapp_phone}?text={urllib.parse.quote(f'Merhaba GKM Elektrik, {city} bölgesindeki tesisimiz için otomasyon / pano teklifi almak istiyoruz.')}"

    head = _render_head(site_url, title, desc, canonical, json.dumps(schema, ensure_ascii=False))
    return f"""{head}
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col justify-between">
    {header_html}
    <main class="flex-1">
        <section class="bg-[#001c30] text-white py-12 px-4 sm:px-6 border-b border-sky-900/50">
            <div class="max-w-5xl mx-auto">
                <nav class="text-xs text-slate-400 mb-4 flex flex-wrap items-center gap-2">
                    <a href="{site_url}/" class="hover:text-white">Ana Sayfa</a>
                    <span>/</span>
                    <a href="{site_url}/hizmet-bolgeleri/" class="hover:text-white">Hizmet Bölgeleri</a>
                    <span>/</span>
                    <span class="text-sky-400 font-semibold">{html.escape(city)}</span>
                </nav>
                <h1 class="text-2xl sm:text-4xl font-black tracking-tight mb-4">{html.escape(h1)}</h1>
                <p class="text-slate-300 text-sm sm:text-base leading-relaxed max-w-3xl mb-6">{html.escape(str(region['hero_summary']))}</p>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 mb-6 text-xs">
                    <div class="bg-white/5 border border-white/10 rounded-xl p-3.5">
                        <span class="text-sky-400 font-bold block mb-1">Sanayi &amp; OSB Kapsamı</span>
                        <span class="text-slate-200">{html.escape(str(region['osb_list']))}</span>
                    </div>
                    <div class="bg-white/5 border border-white/10 rounded-xl p-3.5">
                        <span class="text-emerald-400 font-bold block mb-1">Bölgedeki Öncelikli Sektörler</span>
                        <span class="text-slate-200">{html.escape(str(region['sectors']))}</span>
                    </div>
                </div>
                <div class="flex flex-wrap gap-3">
                    <a href="tel:{whatsapp_phone}" class="bg-sky-600 hover:bg-sky-500 text-white font-bold text-sm px-5 py-3 rounded-xl transition">📞 {phone_display} — Hemen Ara</a>
                    <a href="{wa_link}" target="_blank" rel="noopener" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-sm px-5 py-3 rounded-xl transition">💬 WhatsApp'tan Fotoğraf / Teklif Gönder</a>
                </div>
            </div>
        </section>

        <section class="max-w-5xl mx-auto px-4 sm:px-6 py-10 space-y-10">
            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
                {scope_html}
            </div>

            <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm">
                <h2 class="text-xl font-black text-slate-950 mb-4">{html.escape(city)} İçin İlgili Teknik Rehberler &amp; Araçlar</h2>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    {pillars_html}
                    <a href="{site_url}/hesaplama/" class="flex items-center justify-between bg-amber-50 hover:bg-amber-100 border border-amber-200 rounded-xl px-4 py-3 text-sm font-bold text-amber-900 transition">
                        <span>📐 Ücretsiz Pano, Kablo &amp; Servo Hesaplama Araçları</span>
                        <span>➔</span>
                    </a>
                </div>
            </div>

            <div class="space-y-3">
                <h2 class="text-xl font-black text-slate-950">Sık Sorulan Sorular ({html.escape(city)})</h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {faq_html}
                </div>
            </div>

            <div class="bg-white rounded-2xl border border-slate-200 p-5">
                <div class="text-xs font-extrabold uppercase tracking-wider text-slate-500 mb-3">Diğer Sanayi Bölgelerimiz</div>
                <div class="flex flex-wrap gap-2">
                    {other_regions_html}
                    <a href="{site_url}/hizmet-bolgeleri/" class="text-xs font-bold px-3 py-1.5 rounded-lg bg-sky-600 text-white">Tüm Hizmet Bölgeleri ➔</a>
                </div>
            </div>
        </section>
    </main>
    {footer_html}
</body>
</html>"""
