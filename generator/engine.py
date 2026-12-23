"""
GKM Elektrik & Mühendislik - Programmatic Engineering Hub SSG Compiler
Ultra High-End Corporate Frontend matching gkmelektrik.com
Features:
- Real assets, official logos, brand marquee, project showcase
- Programmatic SEO articles with SVG schematics
- Curated & Live Interactive Engineering Q&A (Discussions Engine)
- 3 Interactive Industrial Engineering Calculators (/hesaplama/)
- Real-World Industrial Project Case Studies (/projeler/)
- Password-Protected Admin Panel (/admin/)
"""

import os
import glob
import re
import json
import shutil
import urllib.parse
from datetime import datetime
from svg_generator import generate_svg_diagram
from calculators_page import generate_calculators_page
from projects_page import generate_projects_page
from admin_page import generate_admin_page
from software_page import generate_software_page
from regions_page import REGIONS, generate_regions_hub_page, generate_region_detail_page
from tools_page import TOOLS, generate_tool_page

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
DIST_DIR = os.path.join(BASE_DIR, "dist")
DOCS_DIR = os.path.join(BASE_DIR, "docs")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
DISCUSSIONS_FILE = os.path.join(BASE_DIR, "generator", "discussions_database.json")
PROJECTS_FILE = os.path.join(BASE_DIR, "generator", "projects_database.json")
LEADS_FILE = os.path.join(BASE_DIR, "generator", "agent_reach_database.json")

CUSTOM_DOMAIN = "muhendislik.gkmelektrik.com"
SITE_URL = f"https://{CUSTOM_DOMAIN}"
MAIN_WEBSITE = "https://gkmelektrik.com"
WHATSAPP_PHONE = "905377029954"
PHONE_DISPLAY = "0537 702 99 54"

CATEGORIES = {
    "makine-otomasyonu": {
        "title": "Makine Otomasyonu",
        "desc": "Özel makine otomasyon yazılımları, servo/step motor senkronizasyonu, hat revizyonu ve elektronik kamlama çözümleri.",
        "icon": "⚙️",
        "color": "sky",
        "img": "assets/gkm_servo_motor_motion.webp"
    },
    "plc-scada-yazilim": {
        "title": "PLC & SCADA Yazılım",
        "desc": "Siemens, Schneider ve Beckhoff PLC programlama, SCADA mimarisi, Endüstriyel IoT ve Modbus/MQTT veri toplama.",
        "icon": "💻",
        "color": "blue",
        "img": "assets/gkm_scada_iot_istasyon.webp"
    },
    "pcb-elektronik-tasarim": {
        "title": "PCB & Elektronik Tasarım",
        "desc": "Çok katmanlı endüstriyel elektronik kart tasarımı, Altium/KiCad şematiği, STM32/ESP32 gömülü yazılım ve prototipleme.",
        "icon": "⚡",
        "color": "emerald",
        "img": "assets/gkm_pcb_stm32_emc.webp"
    },
    "elektrik-panosu-salt": {
        "title": "Elektrik Panosu & Şalt",
        "desc": "Tip testli Ana Dağıtım (ADP), MCC motor kontrol panoları, harmonik filtreli kompanzasyon ve toptan şalt tedariği.",
        "icon": "🛡️",
        "color": "amber",
        "img": "assets/gkm_harmonik_kompanzasyon_panosu.webp"
    }
}


def get_topic_image(article):
    """Return a distinct, topic-matched image path for an article card and page."""
    t_key = (article["slug"] + " " + article["title"]).lower()
    if "elektrikci-makine-bakimci" in t_key:
        return "assets/sakarya-elektrikci-makine-bakimci-ariza-tamiri.webp"
    if "boyahane-otomasyonu" in t_key:
        return "assets/boyahane-takip-programi-canli-mal-surec-izleme.webp"
    if "tekstil-boyahane" in t_key:
        return "assets/tekstil-boyahane-refakat-karti-takip-sistemi.webp"
    if "kantar-ve-tartim-otomasyonu" in t_key:
        return "assets/tir-kantari-ve-kantar-otomasyon-programi.webp"
    if "adaptor-ve-guc-kaynagi" in t_key:
        return "assets/adaptor-test-cihazi-otomasyon-yazilimi-pass.webp"
    if "gkm-ets-enerji-izleme" in t_key:
        return "assets/gkm-ets-enerji-izleme-ozet-paneli.webp"
    if any(k in t_key for k in ("soguk", "soğuk", "ots")):
        return "assets/sakarya-adapazari-soguk-hava-deposu-otomasyonu.webp"
    if "plc-otomasyon-sakarya" in t_key:
        return "assets/sakarya-plc-otomasyon-boy-kesim-hmi.webp"
    if "makine-otomasyonu-sakarya" in t_key:
        return "assets/sakarya-makine-otomasyonu-kumas-sarim.webp"
    if any(k in t_key for k in ("pcb", "emc", "stm32", "can-bus", "kart", "modul", "modül")):
        return "assets/gkm_pcb_stm32_emc.webp"
    if any(k in t_key for k in ("kompanzasyon", "reaktif", "harmonik", "tristor", "tristör")):
        return "assets/gkm_harmonik_kompanzasyon_panosu.webp"
    if any(k in t_key for k in ("lojistik", "konveyor", "konveyör", "siralama", "sıralama", "ambalaj", "paket", "dolum")):
        return "assets/gkm_lojistik_konveyor_hatti.webp"
    if any(k in t_key for k in ("servo", "motion", "ethercat", "senkron", "rezonans", "enkoder")):
        return "assets/gkm_servo_motor_motion.webp"
    if any(k in t_key for k in ("busbar", "plaza", "trafo")):
        return "assets/gkm_fabrika_busbar_dagitim.webp"
    if any(k in t_key for k in ("scada", "iot", "modbus", "rs-485", "rs485", "veri", "scl", "tia-portal")):
        return "assets/gkm_scada_iot_istasyon.webp"
    if any(k in t_key for k in ("kesim", "bicak", "bıçak")):
        return "assets/gkm_kesim_bicak_motor_hmi.webp"
    if any(k in t_key for k in ("tekstil", "kumas", "kumaş", "sarim", "sarım")):
        return "assets/ikizler_tekstil_kumas_kontrol_barkod.webp"
    if any(k in t_key for k in ("terazi", "barkod")):
        return "assets/sakarya-plc-terazi-barkod-entegrasyon.webp"
    if any(k in t_key for k in ("pano", "iec", "salt", "şalt", "dagitim", "dağıtım", "adp", "mcc")):
        return "assets/gkm_10_fabrika_da__t_m_panosu.webp"
    if any(k in t_key for k in ("robot", "emniyet", "iso-13849")):
        return "assets/gkm_11_robotik_hat.webp"
    if any(k in t_key for k in ("kablo", "tesisat")):
        return "assets/gkm_5_kablo_ve_tesisat.webp"
    pool = [
        "assets/gkm_servo_motor_motion.webp",
        "assets/gkm_scada_iot_istasyon.webp",
        "assets/gkm_pcb_stm32_emc.webp",
        "assets/gkm_harmonik_kompanzasyon_panosu.webp",
        "assets/gkm_lojistik_konveyor_hatti.webp",
        "assets/gkm_fabrika_busbar_dagitim.webp",
        "assets/gkm_2__alt_malzemeleri.webp",
    ]
    return pool[sum(ord(c) for c in article["slug"]) % len(pool)]

MARQUEE_PROJECTS = [
    {
        "id": "mq-ots",
        "title": "OTS Soğuk Hava Deposu SCADA & IoT Otomasyonu",
        "desc": "Özşekerci Gıda Çoklu Oda Sıcaklık / Nem & WhatsApp Alarmı",
        "img": "assets/ots_soguk_hava_deposu_otomasyonu.webp",
        "extra_images": ["assets/ozsekerci_gida_scada_soguk_hava.webp"],
        "tag": "SCADA & IoT",
        "specs": "8+ Bağımsız Soğuk Oda, PT100 Sensörler, IP65 Dış Ortam HMI, 4G LTE Alarm",
        "interior": "Dış ortam paslanmaz IP65 karkas, Weidmüller galvanik izoleli analog PT100 klemens grubu, 24V UPS yedekli güç kaynağı ve 4G bulut modem.",
        "components": ["OTS Merkezi SCADA", "IP65 Dokunmatik HMI", "PT100 Sıcaklık Sensörleri", "4G LTE IoT Gateway", "O2/CO2 Gaz Transmitteri"]
    },
    {
        "id": "mq-kumas",
        "title": "Kumaş Kontrol, Metraj & HANA Terazi - Barkodlu Tartım",
        "desc": "İkizler Tekstil Otomatik Kupon Etiketi & Enkoder Ölçümü",
        "img": "assets/ikizler_tekstil_kumas_kontrol_barkod.webp",
        "extra_images": ["assets/kumas_sarim_metraj_makinesi_saha.webp", "assets/terazi_barkod_yazici_plc_entegrasyon.webp"],
        "tag": "Makine Otomasyonu",
        "specs": "±1 mm Metraj Ölçümü, HANA HS-80 RS232 Terazi, Argox Termal Barkod Yazıcı",
        "interior": "Titreşimsiz IP54 makine panosu, optik enkoder diferansiyel sinyal hattı, RS-232 izole terazi ve yazıcı haberleşme portları, invertör gergi kontrolü.",
        "components": ["PLC & Dokunmatik HMI", "HANA Digital Scale HS-80", "Argox Barkod Yazıcı", "Optik Metraj Enkoderi", "Delta / Schneider VFD Sürücü"]
    },
    {
        "id": "mq-kesim",
        "title": "GKM Otomatik Boy Kesim & Dilimleme Makinesi",
        "desc": "Gökmen Elektrik Özel HMI Arayüzü & Giyotin Bıçak Senkronizasyonu",
        "img": "assets/gkm_otomatik_boy_kesim_hmi.webp",
        "extra_images": ["assets/gkm_kesim_bicak_motor_hmi.webp", "assets/gkm_enkoder_kalibrasyon_hmi.webp"],
        "tag": "Özel Makine Yazılımı",
        "specs": "±0.2 mm Kesim Toleransı, Dakikada 45 Kesim, Otomatik Puls/mm Kalibrasyonu",
        "interior": "GKM standartlarında çelik pano, çift yönlü mekanik/optik limit siviç koruması, bıçak motor kontaktör ve termik grubu, Acil Stop güvenlik devresi.",
        "components": ["GKM Özel Tasarım HMI", "GMT Hızlı PLC", "Döner Optik Enkoder", "Giyotin Bıçak Motoru", "Emniyet Limit Siviçleri"]
    },
    {
        "id": "mq-1",
        "title": "Ana Dağıtım & ADP Pano İmalatı",
        "desc": "IEC 61439 Form 4b Tip Testli İmalat",
        "img": "assets/gkm_6_fabrika_da__t_m_panosu.webp",
        "tag": "Pano İmalatı",
        "specs": "2500A Bakır Bara, Form 4b Seperatörlü, Kısa Devre Dayanımı 65kA",
        "interior": "Lazer kesim elektrolitik bakır baralar, epoksi elektrostatik toz boya, kablajda Phoenix Contact yay baskılı klemensler ve kanallı modüler düzen.",
        "components": ["ABB Emax 2 Açık Tip Şalter", "Janitza Enerji Analizörü", "Phoenix Contact Parafudr", "Schneider TeSys Kontaktörler"]
    },
    {
        "id": "mq-2",
        "title": "Robotik Hat & Makine Otomasyonu",
        "desc": "Çok Eksenli Servo Senkronizasyonu",
        "img": "assets/gkm_7_robotik_hat.webp",
        "tag": "Makine Otomasyonu",
        "specs": "Siemens S7-1515T CPU, 4 Eksen S210 Servo, Elektronik Kamlama",
        "interior": "Rittal paslanmaz çelik pano, servo güç ve enkoder kablolarında 360 derece EMC blendaj topraklaması, SICK Ple çift kanal emniyet mimarisi.",
        "components": ["Siemens S7-1515T PLC", "Siemens S210 & 1FK2 Servolar", "SICK deTec4 Işık Bariyeri", "KTP1200 Unified HMI"]
    },
    {
        "id": "mq-3",
        "title": "Fabrika Dağıtım & PLC / SCADA",
        "desc": "Siemens S7-1500 TIA Portal Entegrasyonu",
        "img": "assets/gkm_1_fabrika_otomasyon.webp",
        "tag": "Endüstriyel Yazılım",
        "specs": "Ignition / WinCC SCADA, Modbus TCP & Profinet Veri Toplama",
        "interior": "İklimlendirmeli modüler dikili tip karkas, izole 24V DC yedekli güç kaynağı, fiber optik endüstriyel Ethernet switch altyapısı.",
        "components": ["Siemens S7-1500 PLC", "Moxa Endüstriyel Switch", "Weidmüller PROtop Güç Kaynağı", "Rittal Pano Kliması"]
    },
    {
        "id": "mq-4",
        "title": "Harmonik Filtreli Kompanzasyon",
        "desc": "189 Hz %7 De-Tuned Reaktörlü Pano",
        "img": "assets/gkm_8_kompanzasyon.webp",
        "tag": "Enerji Kalitesi",
        "specs": "800 kVAR Dinamik Tristörlü Kompanzasyon, THD-V <%3",
        "interior": "Epcos 480V ağır hizmet tipi kondansatörler, 189 Hz demir nüveli reaktörler, sıfır geçişli tristör anahtarlama modülleri, termostatik çift fan bacası.",
        "components": ["Epcos / TDK Ağır Hizmet Kondansatör", "%7 De-Tuned Reaktör", "Tristör Modülleri", "Janitza UMG Analizör"]
    },
    {
        "id": "mq-5",
        "title": "MCC Motor Kontrol & Sürücü Panoları",
        "desc": "VFD & Soft Starter Güç Dağıtımı",
        "img": "assets/gkm_4_pano_donan_m_.webp",
        "tag": "MCC Panoları",
        "specs": "16 Motor Çıkışı, Form 3b Bölmelendirme, VFD ve Soft Starter",
        "interior": "Her motor hücresi için bağımsız devre kesici ve termik koruma, havalandırma labirentleri, harici PLC klemens terminalleri.",
        "components": ["Schneider ATV630 Sürücüler", "Schneider TeSys Kontaktör", "Weidmüller Klemensler", "Eaton Motor Koruma"]
    },
    {
        "id": "mq-6",
        "title": "Endüstriyel Busbar & Şalt Altyapısı",
        "desc": "Yüksek Akım Güç İletim Hatları",
        "img": "assets/gkm_9_plaza_busbar.webp",
        "tag": "Tesis Altyapısı",
        "specs": "1600A - 4000A Kompakt Busbar Hatları, Çıkış Kutuları",
        "interior": "Alüminyum gövdeli kalay kaplı bakır iletkenler, yangın bariyerleri, geçmeli kilit mekanizmalı çıkış kutuları ve sigortalı şalterler.",
        "components": ["EAE / Schneider Busbar", "Çıkış Kutuları", "Kompakt Şalterler", "Sismik Askı Sistemleri"]
    }
]

BRAND_LOGOS = [
    {
        "id": "siemens",
        "name": "Siemens",
        "file": "siemens.svg",
        "tagline": "TIA Portal SCL Yazılımı, S7-1200 / S7-1500 PLC & S210 Servo",
        "desc": "GKM Elektrik; Siemens S7-1200, S7-1500 ve S7-1500T teknoloji CPU'larında IEC 61131-3 SCL dilinde modüler makine kodlaması, S210/V90 servo entegrasyonu, WinCC Unified SCADA sistemleri ve tip testli panolarımızda orijinal Sirius şalt komponentleri kullanır.",
        "services": ["S7-1200 & S7-1500 PLC Programlama", "S210 & V90 Servo Sürücü Parametrelendirme", "WinCC SCADA & TIA Portal Entegrasyonu", "Orijinal Sirius Kontaktör & TMŞ Tedariği"],
        "guide_slug": "siemens-s7-1200-ve-s7-1500-scl-programlama-standartlari",
        "guide_title": "Siemens S7-1200 & S7-1500 SCL Programlama Standartları Rehberi"
    },
    {
        "id": "schneider",
        "name": "Schneider Electric",
        "file": "schneider.svg",
        "tagline": "Modicon PLC, Altivar VFD Sürücüler & TeSys Güç Dağıtımı",
        "desc": "Schneider Modicon M241/M251/M262 PLC otomasyonu, Altivar ATV630/ATV930 frekans konvertörleri ile ağır şart motor kontrolü ve IEC 61439 Form 4b panolarımızda TeSys ve Compact NSX şalt kullanımı.",
        "services": ["Modicon PLC & Machine Expert Yazılımı", "Altivar Sürücü Panoları & Harmonik Filtrasyon", "TeSys Emniyet Kontaktörleri & TMŞ Sistemleri", "EcoStruxure IoT ve SCADA Entegrasyonu"],
        "guide_slug": "mcc-motor-kontrol-panosu-soft-starter-ve-vfd-secim-rehberi",
        "guide_title": "MCC Panolarında Sürücü (VFD) vs Soft Starter Seçim Rehberi"
    },
    {
        "id": "abb",
        "name": "ABB",
        "file": "abb.svg",
        "tagline": "ACS Sürücü Sistemleri, Emax 2 Açık Tip Şalter & Robotik",
        "desc": "Ağır sanayi, vinç, ekstruder ve pompa uygulamalarında ABB ACS880 / ACS580 motor sürücüleri entegrasyonu, ADP ana dağıtım panolarında Emax 2 akıllı açık tip şalterler ve robotlu otomasyon hatları.",
        "services": ["ABB ACS Sürücü Devreye Alma & Parametre Ayarı", "Emax 2 & Tmax XT Güç Dağıtım Panoları", "Robotik Hücre ve Hat Otomasyonu", "Harmonik Ölçümü ve Filtre Reaktörü"],
        "guide_slug": "iec-61439-tip-testli-ana-dagitim-panosu-adp-kriterleri",
        "guide_title": "IEC 61439 Tip Testli Ana Dağıtım Panosu (ADP) Tasarım Kriterleri"
    },
    {
        "id": "eaton",
        "name": "Eaton",
        "file": "eaton.svg",
        "tagline": "Moeller Şalt, UPS Kesintisiz Güç & Akıllı Güç Yönetimi",
        "desc": "Moeller serisi kompakt şalterler, motor koruma şalterleri (PKZM), acil aydınlatma ve endüstriyel UPS sistemleri ile tesis altyapılarında kesintisiz ve güvenli elektrik dağıtımı.",
        "services": ["Eaton Moeller Şalt Malzeme Tedariği", "Tip Testli Tali Dağıtım Panoları", "Endüstriyel UPS & Akü Yedekleme", "Enerji Yönetimi ve Güç Analizi"],
        "guide_slug": "iec-61439-tip-testli-ana-dagitim-panosu-adp-kriterleri",
        "guide_title": "Tip Testli Pano & Güç Dağıtımı Çözümlerimiz"
    },
    {
        "id": "phoenix_contact",
        "name": "Phoenix Contact",
        "file": "phoenix_contact.svg",
        "tagline": "Push-in Klemensler, Aşırı Gerilim Parafudrları & Güç Kaynakları",
        "desc": "Panolarımızda titreşime dayanıklı Push-in klemens mimarisi, yıldırım ve aşırı gerilim darbelerine karşı Tip 1+2 parafudr koruması (SEC serisi) ve Quint Power yedekli güç kaynakları.",
        "services": ["Endüstriyel Klemens & Etiketleme Sistemleri", "Aşırı Gerilim ve Parafudr Koruması", "Quint Power 24V DC Kesintisiz Güç", "Sinyal İzolasyon Modülleri"],
        "guide_slug": "endustriyel-ortamlar-icin-4-katmanli-pcb-tasarim-kurallari",
        "guide_title": "Endüstriyel Ortamlar İçin EMC Koruması ve Topraklama"
    },
    {
        "id": "weidmuller",
        "name": "Weidmüller",
        "file": "weidmuller.svg",
        "tagline": "Klippon Pano Kutuları, Röleler & Endüstriyel Bağlantı",
        "desc": "Klippon Ex ve endüstriyel buat kutuları, D-SERIES endüstriyel röleler, kablo kanalları ve pano içi profesyonel klemens etiketleme çözümleri.",
        "services": ["Pano İçi Bağlantı ve Klemens Grupları", "Endüstriyel Röle & Optokuplör Modülleri", "PROtop Güç Kaynakları", "Saha Dağıtım Kutuları"],
        "guide_slug": "iec-61439-tip-testli-ana-dagitim-panosu-adp-kriterleri",
        "guide_title": "Pano İmalatında Tip Test ve Malzeme Kalitesi"
    },
    {
        "id": "omron",
        "name": "Omron",
        "file": "omron.svg",
        "tagline": "Sysmac Otomasyon Platformu, NX/NJ PLC & Emniyet",
        "desc": "Omron Sysmac mimarisi, EtherCAT tabanlı servo kontrolü, endüstriyel optik sensörler ve emniyet ışık bariyerleri ile yüksek hızlı paketleme makineleri otomasyonu.",
        "services": ["Omron Sysmac Studio & NX1P/NJ PLC Yazılımı", "1S Serisi Servo Sürücü Senkronizasyonu", "G9SE Emniyet Röleleri & Işık Perdeleri", "Endüstriyel Fotoelektrik Sensörler"],
        "guide_slug": "servo-motor-surucu-parametre-ayari-ve-rezonans-filtreleme",
        "guide_title": "Servo Sürücü Kazanç Ayarı ve Rezonans Filtreleme"
    },
    {
        "id": "beckhoff",
        "name": "Beckhoff Automation",
        "file": "beckhoff.svg",
        "tagline": "TwinCAT 3, EtherCAT I/O & PC Tabanlı Hareket Kontrolü",
        "desc": "Beckhoff IPC ve gömülü PC'ler üzerinde TwinCAT 3 NC/CNC hareket kontrolü, mikrosaniye seviyesinde EtherCAT I/O terminalleri ve çok eksenli kartezyen robot yazılımı.",
        "services": ["TwinCAT 3 C++/ST Hareket Kontrolü", "EtherCAT Yüksek Hızlı Giriş/Çıkış Modülleri", "Endüstriyel PC ve Panel PC Entegrasyonu", "Elektronik Kam ve Kinematik Çözümler"],
        "guide_slug": "paketleme-makinesi-plc-servo-yazilim-revizyonu",
        "guide_title": "Çok Eksenli Makine Otomasyonu ve Servo Çözümleri"
    },
    {
        "id": "delta",
        "name": "Delta Electronics",
        "file": "delta.svg",
        "tagline": "AS Serisi PLC, ASDA Servo & VFD Motor Sürücüleri",
        "desc": "Fiyat/performans odaklı özel makinelerde Delta AS200/AS300 PLC, ASDA-A2/A3 servo motor sistemleri ve MS300/C2000 frekans invertörleri ile hat revizyonları.",
        "services": ["Delta PLC & ISPSoft Programlama", "ASDA-A2/A3 Servo Sürücü Ayarları", "DOP-100 HMI Ekran Tasarımı", "VFD İnvertör Panosu İmalatı"],
        "guide_slug": "paketleme-makinesi-plc-servo-yazilim-revizyonu",
        "guide_title": "Paketleme ve Dolum Makinelerinde PLC & Servo Revizyonu"
    },
    {
        "id": "festo",
        "name": "Festo",
        "file": "festo.svg",
        "tagline": "Pnömatik Valf Adaları, Silindirler & Elektrikli Aktüatörler",
        "desc": "Profinet / EtherCAT haberleşmeli Festo CPX/MPA valf adaları, hassas pnömatik silindirler ve elektro-mekanik lineer eksenler ile makine mekaniği otomasyonu.",
        "services": ["Valf Adası Pano Entegrasyonu", "Oransal Basınç Regülasyonu", "Elektrikli Silindir & Sürücü Kurulumu", "Hava Hazırlama & Filtre Regülatör Grupları"],
        "guide_slug": "paketleme-makinesi-plc-servo-yazilim-revizyonu",
        "guide_title": "Makine Otomasyonu ve Pnömatik-Servo Entegrasyonu"
    },
    {
        "id": "sick",
        "name": "SICK Sensor Intelligence",
        "file": "sick.svg",
        "tagline": "Emniyet Işık Bariyerleri, Lazer Alan Tarayıcı & Optik Sensörler",
        "desc": "ISO 13849-1 Ple emniyet standartlarında deTec4 ışık bariyerleri, microScan3 lazer alan tarayıcılar, kontrast renk fotoselleri ve barkod okuma sistemleri.",
        "services": ["Makine Emniyet Devresi Projelendirmesi", "SICK deTec4 & miniTwin Işık Perdeleri", "Lazer Alan Tarayıcı Emniyet Alanı Çizimi", "Yüksek Hızlı Renk Kontrast Fotoselleri"],
        "guide_slug": "iso-13849-1-makine-emniyet-devresi-tasarimi-sil-pl-hesabi",
        "guide_title": "ISO 13849-1 Standardına Göre Makine Emniyet Devresi Tasarımı"
    }
]

def urllib_quote(text):
    return urllib.parse.quote(text)


def load_discussions():
    if os.path.exists(DISCUSSIONS_FILE):
        try:
            with open(DISCUSSIONS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}


def load_projects():
    if os.path.exists(PROJECTS_FILE):
        try:
            with open(PROJECTS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def load_agent_reach_leads():
    if os.path.exists(LEADS_FILE):
        try:
            with open(LEADS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []


def parse_frontmatter(content):
    meta = {}
    body = content
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            fm_text = parts[1]
            body = parts[2]
            for line in fm_text.strip().splitlines():
                if ":" in line:
                    key, val = line.split(":", 1)
                    meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta, body.strip()


def markdown_to_html(md):
    lines = md.splitlines()
    html_lines = []
    in_code = False
    code_lang = ""
    code_buffer = []

    for line in lines:
        if line.startswith("```"):
            if not in_code:
                in_code = True
                code_lang = line[3:].strip()
                code_buffer = []
            else:
                in_code = False
                escaped_code = (
                    "\n".join(code_buffer)
                    .replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                )
                html_lines.append(
                    f'<div class="my-6 rounded-2xl overflow-hidden border border-slate-700 bg-slate-950 shadow-xl">'
                    f'<div class="bg-slate-900 px-4 py-2 text-[11px] font-mono text-sky-400 font-bold border-b border-slate-800 flex items-center justify-between">'
                    f'<span>{code_lang.upper() if code_lang else "KOD ÖRNEĞİ"}</span>'
                    f'<span class="text-slate-500">GKM Endüstriyel Standart</span>'
                    f'</div>'
                    f'<pre class="p-4 text-xs font-mono text-emerald-300 overflow-x-auto leading-relaxed">{escaped_code}</pre>'
                    f'</div>'
                )
            continue

        if in_code:
            code_buffer.append(line)
            continue

        def fmt_inline(s):
            s = re.sub(r"\*\*(.*?)\*\*", r"<strong class='font-black text-slate-900'>\1</strong>", s)
            return re.sub(r"`(.*?)`", r"<code class='bg-slate-100 text-sky-700 font-mono text-xs px-1.5 py-0.5 rounded border border-slate-200'>\1</code>", s)

        # Headings
        if line.startswith("### "):
            html_lines.append(f'<h3 class="text-xl font-black text-slate-900 mt-8 mb-3 flex items-center gap-2"><span class="w-2 h-2 rounded-full bg-sky-500"></span>{fmt_inline(line[4:].strip())}</h3>')
        elif line.startswith("## "):
            html_lines.append(f'<h2 class="text-2xl sm:text-3xl font-black text-slate-950 mt-10 mb-4 pb-2 border-b border-slate-200">{fmt_inline(line[3:].strip())}</h2>')
        elif line.startswith("# "):
            html_lines.append(f'<h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-6">{fmt_inline(line[2:].strip())}</h1>')
        elif line.startswith("> "):
            html_lines.append(f'<blockquote class="border-l-4 border-sky-500 bg-sky-50/70 text-slate-800 p-4 my-6 rounded-r-2xl text-sm font-medium leading-relaxed italic">{fmt_inline(line[2:].strip())}</blockquote>')
        elif line.startswith("- "):
            html_lines.append(f'<li class="text-slate-700 text-sm sm:text-base leading-relaxed ml-4 list-disc mb-1.5">{fmt_inline(line[2:].strip())}</li>')
        elif re.match(r"^\d+\.\s", line):
            content = re.sub(r"^\d+\.\s", "", line)
            html_lines.append(f'<li class="text-slate-700 text-sm sm:text-base leading-relaxed ml-4 list-decimal mb-1.5">{fmt_inline(content.strip())}</li>')
        elif line.strip() == "":
            html_lines.append('<div class="h-3"></div>')
        else:
            html_lines.append(f'<p class="text-slate-700 text-sm sm:text-base leading-relaxed mb-4">{fmt_inline(line)}</p>')

    return "\n".join(html_lines)


def load_all_articles():
    articles = []
    files = glob.glob(os.path.join(CONTENT_DIR, "**", "*.md"), recursive=True)
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            content = fp.read()
        meta, body = parse_frontmatter(content)
        if meta.get("slug"):
            meta["html_body"] = markdown_to_html(body)
            articles.append(meta)

    # Sort newest first
    articles.sort(key=lambda x: x.get("date", ""), reverse=True)
    return articles


def get_base_header(active_nav=""):
    return f"""
    <!-- Top Announcement Bar (Deep Navy matching gkmelektrik.com) -->
    <div class="bg-[#001c30] text-slate-300 text-xs py-2.5 px-4 border-b border-sky-950">
        <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
            <div class="flex items-center gap-2">
                <span class="inline-block w-2 h-2 rounded-full bg-sky-400 animate-pulse"></span>
                <span class="font-bold text-white">GKM Elektrik & Mühendislik:</span>
                <span class="hidden md:inline text-slate-300">Özel Makine Otomasyonu, PLC/SCADA, PCB ve Tip Testli Pano İmalatı</span>
            </div>
            <div class="flex items-center gap-5 text-xs font-semibold">
                <a href="{SITE_URL}/hesaplama/" class="text-amber-400 hover:text-amber-300 flex items-center gap-1 transition">
                    <span>⚡ <b>Mühendislik Hesaplama Araçları</b></span>
                </a>
                <a href="{MAIN_WEBSITE}" target="_blank" class="text-sky-400 hover:text-sky-300 flex items-center gap-1 transition hidden sm:flex">
                    <span>Resmi Şalt Mağazası: <b>gkmelektrik.com</b></span> ➔
                </a>
                <a href="tel:{WHATSAPP_PHONE}" class="text-slate-300 hover:text-white hidden lg:flex items-center gap-1">
                    <span>📞 {PHONE_DISPLAY}</span>
                </a>
            </div>
        </div>
    </div>

    <!-- Main Clean Navigation Header (White with backdrop blur) -->
    <header class="bg-white/95 backdrop-blur-md border-b border-slate-200 sticky top-0 z-50 shadow-sm">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 h-20 flex items-center justify-between gap-4">
            
            <!-- Real Official Logo from gkmelektrik.com -->
            <a href="{SITE_URL}/" class="flex items-center gap-3">
                <img src="{SITE_URL}/assets/logo.webp" alt="Gökmen Elektrik Logo" class="h-10 sm:h-12 w-auto object-contain">
                <div class="border-l border-slate-200 pl-3 hidden sm:block">
                    <span class="text-xs font-black tracking-wider text-slate-900 block uppercase">MÜHENDİSLİK HUB</span>
                    <span class="text-[10px] text-sky-700 font-bold uppercase tracking-wider block">Endüstriyel Otomasyon & Ar-Ge</span>
                </div>
            </a>

            <!-- Nav Links -->
            <nav class="hidden xl:flex items-center gap-6 text-xs sm:text-sm font-bold text-slate-700">
                <a href="{SITE_URL}/makine-otomasyonu/" class="hover:text-sky-600 transition {'text-sky-600 border-b-2 border-sky-600 pb-1' if active_nav == 'makine-otomasyonu' else ''}">Makine Otomasyonu</a>
                <a href="{SITE_URL}/plc-scada-yazilim/" class="hover:text-sky-600 transition {'text-sky-600 border-b-2 border-sky-600 pb-1' if active_nav == 'plc-scada-yazilim' else ''}">PLC & SCADA</a>
                <a href="{SITE_URL}/pcb-elektronik-tasarim/" class="hover:text-sky-600 transition {'text-sky-600 border-b-2 border-sky-600 pb-1' if active_nav == 'pcb-elektronik-tasarim' else ''}">PCB Tasarımı</a>
                <a href="{SITE_URL}/elektrik-panosu-salt/" class="hover:text-sky-600 transition {'text-sky-600 border-b-2 border-sky-600 pb-1' if active_nav == 'elektrik-panosu-salt' else ''}">Pano & Şalt</a>
                <a href="{SITE_URL}/isletme-yazilimlari-web/" class="hover:text-indigo-600 transition text-indigo-700 flex items-center gap-1 {'font-extrabold border-b-2 border-indigo-600 pb-1' if active_nav == 'isletme-yazilimlari-web' else ''}"><span>💻 Yazılım & Web</span></a>
                <a href="{SITE_URL}/projeler/" class="hover:text-sky-600 transition {'text-sky-600 border-b-2 border-sky-600 pb-1' if active_nav == 'projeler' else ''}">Vaka Analizleri</a>
                <a href="{SITE_URL}/hesaplama/" class="hover:text-sky-600 transition text-amber-600 flex items-center gap-1.5 {'font-extrabold underline' if active_nav == 'hesaplama' else ''}">
                    <span>📐 Hesaplama</span>
                    <span class="bg-amber-100 text-amber-800 text-[10px] font-black px-1.5 py-0.5 rounded-full uppercase">Ücretsiz</span>
                </a>
            </nav>

            <!-- Conversion Action Buttons -->
            <div class="flex items-center gap-3">
                <a href="{MAIN_WEBSITE}" target="_blank" class="hidden md:inline-flex bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold py-2.5 px-3.5 rounded-xl border border-slate-300 transition">
                    gkmelektrik.com ↗
                </a>

                <a href="https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote('Merhaba GKM Elektrik, mühendislik projemiz için teknik görüşme ve teklif almak istiyoruz.')}" target="_blank" rel="noopener" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm py-2.5 px-4 sm:px-5 rounded-full shadow-lg shadow-emerald-500/20 transition flex items-center gap-2">
                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981z"/></svg>
                    <span>WhatsApp Proje Danış</span>
                </a>
            </div>

        </div>
    </header>
    """


def get_base_footer():
    return f"""
    <!-- Mobile Sticky Action Bar -->
    <div class="lg:hidden fixed bottom-0 left-0 right-0 z-50 bg-white/95 border-t border-slate-200 backdrop-blur-lg px-4 py-2.5 flex items-center justify-between gap-2 shadow-2xl">
        <a href="{SITE_URL}/hesaplama/" class="flex-1 bg-amber-500 hover:bg-amber-600 text-slate-950 font-black text-xs py-2.5 px-2 rounded-xl flex items-center justify-center gap-1 shadow">
            📐 Hesaplayıcılar
        </a>
        <a href="https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote('Merhaba GKM Elektrik, teknik projemiz için şema/liste gönderip teklif almak istiyoruz.')}" target="_blank" class="flex-1 bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs py-2.5 px-2 rounded-xl shadow-lg shadow-emerald-500/25 flex items-center justify-center gap-1">
            <span>WhatsApp Şema Gönder</span>
        </a>
    </div>

    <!-- Corporate Footer (Deep Navy) -->
    <footer class="border-t border-slate-200 bg-[#001c30] text-slate-400 text-xs py-14 pb-24 lg:pb-14">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <div class="grid grid-cols-1 md:grid-cols-4 gap-8 pb-10 border-b border-slate-800">
                <div class="md:col-span-1">
                    <img src="{SITE_URL}/assets/logo.webp" alt="Gökmen Elektrik Logo" class="h-10 w-auto object-contain brightness-0 invert mb-4">
                    <p class="text-slate-300 leading-relaxed text-xs mb-4">
                        Özel makine otomasyonu, PLC/SCADA yazılımı, çok katmanlı endüstriyel PCB tasarımı ve IEC 61439 tip testli pano imalatı.
                    </p>
                    <a href="{MAIN_WEBSITE}" target="_blank" class="text-sky-400 font-bold hover:underline block mb-2">
                        ➔ Resmi E-Ticaret: gkmelektrik.com
                    </a>
                    <a href="{SITE_URL}/admin/" class="text-slate-500 hover:text-slate-400 font-semibold block text-[11px]">
                        🔐 Soru-Cevap Yönetici Girişi
                    </a>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase text-xs tracking-wider mb-3">Mühendislik Çözümleri</h4>
                    <ul class="space-y-2">
                        <li><a href="{SITE_URL}/makine-otomasyonu/" class="hover:text-sky-400 transition">Makine Otomasyonu & Servo</a></li>
                        <li><a href="{SITE_URL}/plc-scada-yazilim/" class="hover:text-sky-400 transition">PLC Programlama & SCADA</a></li>
                        <li><a href="{SITE_URL}/pcb-elektronik-tasarim/" class="hover:text-sky-400 transition">Özel PCB & Gömülü Sistemler</a></li>
                        <li><a href="{SITE_URL}/elektrik-panosu-salt/" class="hover:text-sky-400 transition">Tip Testli Pano & Kompanzasyon</a></li>
                        <li><a href="{SITE_URL}/projeler/" class="hover:text-sky-400 transition">Gerçek Vaka Analizleri</a></li>
                        <li><a href="{SITE_URL}/hizmet-bolgeleri/" class="hover:text-sky-400 transition text-sky-300 font-semibold">📍 Hizmet Bölgeleri (14 OSB)</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase text-xs tracking-wider mb-3">Hesaplama Araçları (0 TL)</h4>
                    <ul class="space-y-2 text-slate-300">
                        <li><a href="{SITE_URL}/hesaplama/#kompanzasyon-hesabi" class="hover:text-amber-400 transition">📊 Harmonik Kompanzasyon Hesabı</a></li>
                        <li><a href="{SITE_URL}/arac/motor-akimi-ve-sigorta-hesaplama/" class="hover:text-amber-400 transition">⚡ Motor Akımı &amp; Sigorta Hesaplama</a></li>
                        <li><a href="{SITE_URL}/arac/soguk-oda-kapasite-hesaplama/" class="hover:text-amber-400 transition">❄️ Soğuk Oda Kapasite (kW/BTU)</a></li>
                        <li><a href="{SITE_URL}/arac/kompanzasyon-kvar-hesaplama/" class="hover:text-amber-400 transition">🔋 Kompanzasyon kVAr &amp; Ceza Riski</a></li>
                        <li><a href="{SITE_URL}/hesaplama/#kablo-kesiti-hesabi" class="hover:text-amber-400 transition">🔌 IEC Kablo Kesiti & Gerilim Düşümü</a></li>
                        <li><a href="{SITE_URL}/hesaplama/#servo-tork-hesabi" class="hover:text-amber-400 transition">⚙️ Servo Motor Tork & Güç Seçimi</a></li>
                        <li><a href="{SITE_URL}/admin/" class="hover:text-sky-400 transition">💬 Soru & Tartışma Yönetimi</a></li>
                    </ul>
                </div>

                <div>
                    <h4 class="font-bold text-white uppercase text-xs tracking-wider mb-3">İletişim & Fabrika Destek</h4>
                    <ul class="space-y-2 text-slate-300 mb-4">
                        <li><b>Telefon:</b> <a href="tel:{WHATSAPP_PHONE}" class="hover:text-white">{PHONE_DISPLAY}</a></li>
                        <li><b>WhatsApp Destek:</b> <a href="https://wa.me/{WHATSAPP_PHONE}" target="_blank" class="hover:text-emerald-400">+90 537 702 99 54</a></li>
                        <li><b>Adres:</b> Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya</li>
                        <li><b>Hizmet Sahası:</b> Sakarya, Düzce, Bolu, Kocaeli, Gebze, İstanbul &amp; Tüm Türkiye</li>
                    </ul>
                    <a href="https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote('Merhaba, projemiz için teknik döküman paylaşmak istiyoruz.')}" target="_blank" class="inline-block bg-sky-600 hover:bg-sky-500 text-white px-4 py-2 rounded-xl text-xs font-bold transition shadow-md">
                        Şema &amp; Liste Gönder ➔
                    </a>
                </div>
            </div>

            <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-[11px] text-slate-400">
                <p>© 2026 GKM Elektrik &amp; Otomasyon Sistemleri (Muhammet Mustafa Gökmen). Tüm hakları saklıdır.</p>
                <div class="flex flex-wrap items-center gap-4">
                    <a href="{SITE_URL}/gizlilik-kvkk/" class="text-sky-400 hover:text-white font-bold underline underline-offset-4">⚖️ KVKK Aydınlatma Metni, Çerez &amp; Gizlilik Politikası</a>
                </div>
            </div>
        </div>
    </footer>
    """


def build_homepage(articles):
    header = get_base_header(active_nav="")
    footer = get_base_footer()

    # Brand logo cards HTML with interactive modal trigger
    brands_html = "".join([
        f'<button onclick="openBrandModal(\'{b["id"]}\')" title="{b["name"]} Çözümlerimiz ve Ürünleri İncele" class="flex items-center justify-center bg-white border border-slate-200 hover:border-sky-500 hover:shadow-lg px-6 py-3 rounded-2xl shadow-sm transition-all duration-300 min-w-[150px] sm:min-w-[170px] h-16 group cursor-pointer text-left">'
        f'<img src="{SITE_URL}/assets/brands/{b["file"]}" alt="{b["name"]} Logo" class="h-7 max-h-7 max-w-[110px] sm:max-w-[130px] w-auto object-contain transition duration-300 group-hover:scale-105" loading="lazy">'
        f'</button>'
        for b in BRAND_LOGOS * 2
    ])

    # Real project marquee cards HTML with interior deep-dive inspection & lightbox
    project_cards = []
    for p in MARQUEE_PROJECTS:
        wa_text = urllib_quote(f"Merhaba GKM Elektrik, {p['title']} benzeri projemiz için bilgi ve teklif almak istiyoruz.")
        project_cards.append(
            f'<div class="flex-none w-[320px] bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-md hover:shadow-xl hover:border-sky-500 transition duration-300 flex flex-col">'
            f'<div class="h-48 overflow-hidden bg-slate-900 relative cursor-pointer group" onclick="openLightbox(\'{SITE_URL}/{p["img"]}\', \'{p["title"]}\')">'
            f'<img src="{SITE_URL}/{p["img"]}" alt="{p["title"]}" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">'
            f'<span class="absolute top-3 left-3 bg-sky-600 text-white font-extrabold text-[10px] px-2.5 py-1 rounded-full uppercase shadow">{p["tag"]}</span>'
            f'<span class="absolute bottom-2 right-2 bg-black/75 hover:bg-black text-white text-[10px] font-bold px-2 py-1 rounded-lg backdrop-blur-sm flex items-center gap-1 shadow">🔍 Fotoğrafı Büyüt</span>'
            f'</div>'
            f'<div class="p-4 flex-1 flex flex-col justify-between">'
            f'<div>'
            f'<h4 class="font-black text-slate-900 text-sm leading-snug mb-1">{p["title"]}</h4>'
            f'<p class="text-slate-500 text-xs font-medium mb-2">{p["desc"]}</p>'
            f'<div class="bg-slate-50 border border-slate-200/80 rounded-xl p-2.5 mb-3 text-[11px] text-slate-600 leading-tight"><b>Öne Çıkan Standart:</b> {p.get("specs", "")}</div>'
            f'</div>'
            f'<div class="pt-2 border-t border-slate-100 flex items-center justify-between gap-2">'
            f'<button onclick="openMarqueeModal(\'{p["id"]}\')" class="bg-sky-50 hover:bg-sky-100 text-sky-700 border border-sky-200 font-extrabold text-[11px] py-1.5 px-3 rounded-xl transition flex items-center gap-1 shadow-sm">'
            f'<span>🔍 Panonun İçine Bak</span>'
            f'</button>'
            f'<a href="https://wa.me/{WHATSAPP_PHONE}?text={wa_text}" target="_blank" class="bg-emerald-600 hover:bg-emerald-700 text-white text-[11px] font-bold py-1.5 px-2.5 rounded-xl shadow flex items-center gap-1">'
            f'<span>Teklif</span> ➔'
            f'</a>'
            f'</div>'
            f'</div>'
            f'</div>'
        )
    project_cards_html = "".join(project_cards)

    # Articles HTML (Daily Presentation Feed)
    cards_html = ""
    for a in articles:
        cat_info = CATEGORIES.get(a["category"], {})
        cat_img = get_topic_image(a)

        cards_html += f"""
        <article class="bg-white rounded-2xl border border-slate-200 hover:border-sky-500 transition-all duration-300 hover:shadow-xl hover:-translate-y-1 flex flex-col justify-between overflow-hidden group">
            <div class="h-44 bg-slate-900 relative overflow-hidden">
                <img src="{SITE_URL}/{cat_img}" alt="{a['title']}" class="w-full h-full object-cover opacity-90 group-hover:scale-105 group-hover:opacity-100 transition duration-500">
                <div class="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent"></div>
                <span class="absolute bottom-3 left-3 bg-white text-slate-900 font-extrabold text-[10px] px-3 py-1 rounded-full uppercase shadow">
                    {a.get('category_title', 'Mühendislik')}
                </span>
            </div>

            <div class="p-6 flex-1 flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between text-xs font-bold text-slate-400 mb-2">
                        <span class="text-sky-600 font-extrabold">⏱️ {a.get('reading_time', '7 dk')}</span>
                        <span>📅 {a.get('date', 'Güncel')}</span>
                    </div>

                    <h3 class="text-base sm:text-lg font-black text-slate-900 leading-snug group-hover:text-sky-600 transition mb-3">
                        <a href="{SITE_URL}/rehber/{a['slug']}/">{a['title']}</a>
                    </h3>

                    <p class="text-slate-600 text-xs sm:text-sm line-clamp-3 leading-relaxed mb-6 font-medium">
                        {a['summary']}
                    </p>
                </div>

                <div class="pt-4 border-t border-slate-100 flex items-center justify-between">
                    <span class="text-[11px] font-semibold text-slate-500">🎯 {a.get('target_audience', 'Mühendisler')}</span>
                    <a href="{SITE_URL}/rehber/{a['slug']}/" class="text-sky-600 hover:text-sky-700 font-bold text-xs flex items-center gap-1 group-hover:translate-x-1 transition">
                        <span>Teknik Analizi İncele</span> ➔
                    </a>
                </div>
            </div>
        </article>
        """

    full_html = f"""<!DOCTYPE html>
<html lang="tr" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sakarya &amp; Adapazarı Otomasyon | GKM Elektrik Mühendislik, PLC/SCADA, Soğuk Hava Otomasyonu</title>
    <meta name="description" content="Sakarya ve Adapazarı merkezli GKM Elektrik: Endüstriyel otomasyon, soğuk hava otomasyonu, Siemens/Beckhoff PLC ve SCADA yazılımı, PCB tasarımı ve IEC 61439 pano imalatı.">
    <meta name="keywords" content="sakarya otomasyon, adapazarı otomasyon, soğuk hava otomasyonu, sakarya elektrik pano imalatı, gökmen elektrik, makine otomasyonu, plc programlama, scada yazılımı, arifiye hendek akyazı otomasyon">
    <link rel="icon" href="{SITE_URL}/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="192x192" href="{SITE_URL}/assets/favicon-192.png">
    <link rel="icon" type="image/png" sizes="96x96" href="{SITE_URL}/assets/favicon-96.png">
    <link rel="icon" type="image/png" sizes="48x48" href="{SITE_URL}/assets/favicon-48.png">
    <link rel="apple-touch-icon" href="{SITE_URL}/assets/apple-touch-icon.png">
    <link rel="canonical" href="{SITE_URL}/">

    <!-- OpenGraph / Social Metadata -->
    <meta property="og:type" content="website">
    <meta property="og:title" content="GKM Elektrik & Mühendislik | Endüstriyel Otomasyon & Pano İmalatı">
    <meta property="og:description" content="Özel makine otomasyonu, kumaş kontrol terazisi, OTS soğuk hava SCADA ve tip testli pano çözümleri.">
    <meta property="og:url" content="{SITE_URL}/">
    <meta property="og:image" content="{SITE_URL}/assets/ots_soguk_hava_deposu_otomasyonu.webp">
    <meta name="twitter:card" content="summary_large_image">

    <!-- Schema.org Structured Data (Industrial & Engineering LocalBusiness) -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@type": "LocalBusiness",
      "name": "Gökmen Elektrik & Mühendislik Otomasyon Sistemleri",
      "logo": "{SITE_URL}/assets/favicon-192.png",
      "image": "{SITE_URL}/assets/ots_soguk_hava_deposu_otomasyonu.webp",
      "telephone": "+90 537 702 99 54",
      "url": "{SITE_URL}",
      "address": {{
        "@type": "PostalAddress",
        "streetAddress": "Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2",
        "addressLocality": "Geyve / Adapazarı, Sakarya",
        "addressRegion": "Sakarya",
        "postalCode": "54700",
        "addressCountry": "TR"
      }},
      "hasMap": "https://www.google.com/maps/search/?api=1&query=Gazi+S%C3%BCleyman+Pa%C5%9Fa+Mah.+Hac%C4%B1+Mecit+Efendi+Sk.+No+8+Geyve+Sakarya",
      "areaServed": ["Sakarya", "Adapazarı", "Geyve", "Arifiye", "Hendek", "Akyazı", "Erenler", "Serdivan", "Pamukova", "Sapanca", "Düzce", "Bolu", "Kocaeli", "İzmit", "Kartepe", "Gebze", "Dilovası", "İstanbul", "Tuzla", "Bursa", "Bilecik"],
      "geo": {{
        "@type": "GeoCoordinates",
        "latitude": 40.7731,
        "longitude": 30.3948
      }},
      "priceRange": "$$",
      "sameAs": [
        "https://gkmelektrik.com",
        "https://github.com/gokmen-54",
        "https://dev.to/mustafa_gkmen_d2f5ffd402",
        "https://medium.com/@mgokmen842"
      ]
    }}
    </script>

    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
        body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
        
        .gkm-watermark {{
            font-size: clamp(40px, 8vw, 120px);
            font-weight: 900;
            color: transparent;
            -webkit-text-stroke: 1.5px rgba(255, 255, 255, 0.08);
            letter-spacing: -2px;
            line-height: 0.85;
            user-select: none;
            pointer-events: none;
            text-transform: uppercase;
        }}

        @keyframes marquee {{
            0% {{ transform: translateX(0); }}
            100% {{ transform: translateX(-50%); }}
        }}
        .animate-marquee {{
            display: flex;
            width: max-content;
            animation: marquee 25s linear infinite;
        }}
        .animate-marquee:hover {{
            animation-play-state: paused;
        }}
    </style>
</head>
<body class="bg-slate-50 text-slate-800 font-sans antialiased selection:bg-sky-500 selection:text-white min-h-screen flex flex-col justify-between">

    {header}

    <!-- Hero Section -->
    <section class="relative bg-gradient-to-br from-[#001c30] via-[#001726] to-[#00111f] text-white pt-14 pb-16 border-b border-sky-950 overflow-hidden">
        <div class="absolute inset-0 opacity-10 bg-[radial-gradient(#38bdf8_1px,transparent_1px)] [background-size:16px_16px] pointer-events-none"></div>
        
        <div class="max-w-7xl mx-auto px-4 sm:px-6 relative z-10">
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
                
                <!-- Left Column -->
                <div class="lg:col-span-7 text-left">
                    <div class="gkm-watermark mb-2">GKM ELEKTRİK</div>
                    
                    <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-sky-900/60 border border-sky-400/30 text-sky-300 text-xs font-bold mb-4">
                        <span>⚡ GÖKMEN ELEKTRİK & OTOMASYON MÜHENDİSLİK SİSTEMLERİ</span>
                    </div>

                    <h1 class="text-3xl sm:text-5xl font-black text-white tracking-tight leading-tight mb-4">
                        Sakarya &amp; Adapazarı <span class="text-sky-400">Endüstriyel Otomasyon</span>, PLC/SCADA ve Elektrik Pano Mühendisliği
                    </h1>

                    <p class="text-slate-300 text-sm sm:text-base leading-relaxed mb-8 max-w-2xl font-medium">
                        Sakarya 1. OSB, Adapazarı, Arifiye, Hendek ve Marmara Bölgesi tesisleri için anahtar teslim <strong>makine otomasyonu</strong>, <strong>PLC &amp; SCADA yazılımı</strong>, soğuk hava otomasyonu, 4 katmanlı gömülü PCB ve IEC 61439 elektrik pano imalatı tek çatı altında.
                    </p>

                    <!-- Hero Action Buttons -->
                    <div class="flex flex-wrap items-center gap-3">
                        <a href="https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote('Merhaba GKM Elektrik, projemiz için şema/şartname gönderip teknik teklif almak istiyoruz.')}" target="_blank" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-sm py-3.5 px-6 rounded-2xl shadow-xl shadow-emerald-500/20 transition transform hover:scale-105 flex items-center gap-2">
                            <span>💬 WhatsApp ile Şema / Proje Danış</span>
                        </a>
                        
                        <a href="{SITE_URL}/hesaplama/" class="bg-amber-500 hover:bg-amber-400 text-slate-950 font-black text-sm py-3.5 px-6 rounded-2xl shadow-lg transition flex items-center gap-2">
                            <span>📐 Ücretsiz Hesaplama Araçları</span> ➔
                        </a>
                    </div>

                    <!-- Industrial Trust Badges -->
                    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 mt-10 pt-8 border-t border-slate-800/80 text-left">
                        <div>
                            <span class="text-xl font-black text-sky-400 block">IEC 61439</span>
                            <span class="text-[11px] text-slate-400 font-semibold">Tip Testli Pano</span>
                        </div>
                        <div>
                            <span class="text-xl font-black text-emerald-400 block">TIA & SCL</span>
                            <span class="text-[11px] text-slate-400 font-semibold">Siemens & Beckhoff</span>
                        </div>
                        <div>
                            <span class="text-xl font-black text-amber-400 block">4-Katman EMC</span>
                            <span class="text-[11px] text-slate-400 font-semibold">Endüstriyel PCB</span>
                        </div>
                        <div>
                            <span class="text-xl font-black text-indigo-400 block">7/24 Saha</span>
                            <span class="text-[11px] text-slate-400 font-semibold">Devreye Alma</span>
                        </div>
                    </div>
                </div>

                <!-- Right Column: Workshop Image -->
                <div class="lg:col-span-5">
                    <div class="relative rounded-3xl overflow-hidden border-2 border-sky-400/30 shadow-2xl bg-slate-900 group">
                        <img src="{SITE_URL}/assets/gkm_0_g_kmen_elektrik__amp__otomasyo.webp" alt="Gökmen Elektrik & Otomasyon - Pano İmalatı ve Atölye" class="w-full h-[400px] object-cover group-hover:scale-105 transition duration-700" loading="eager">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#001c30] via-transparent to-transparent"></div>
                        <div class="absolute bottom-4 left-4 right-4 bg-white/90 backdrop-blur-md rounded-2xl p-4 border border-slate-200 text-slate-900">
                            <div class="flex items-center gap-2 text-xs font-black text-sky-700 uppercase mb-1">
                                <span class="w-2 h-2 rounded-full bg-emerald-500 animate-ping"></span>
                                <span>GÖKMEN ELEKTRİK SAHA EKİBİ &amp; İMALAT</span>
                            </div>
                            <p class="text-xs font-bold text-slate-700 leading-snug">
                                Kendi atölyemizde tip testli pano montajı, kablaj ve test süreçleri uzman mühendis kadromuzla yürütülmektedir.
                            </p>
                        </div>
                    </div>
                </div>

            </div>
        </div>
    </section>

    <!-- Interactive Free Engineering Tools Callout Banner -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 -mt-6 z-20 relative">
        <div class="bg-gradient-to-r from-amber-500 via-amber-400 to-yellow-500 rounded-3xl p-6 sm:p-8 text-slate-950 shadow-2xl border border-amber-300 flex flex-col md:flex-row items-center justify-between gap-6">
            <div class="flex items-center gap-4">
                <div class="w-14 h-14 rounded-2xl bg-slate-950 text-amber-400 flex items-center justify-center text-3xl font-black shadow">
                    📐
                </div>
                <div>
                    <span class="bg-slate-950 text-white font-extrabold text-[10px] px-2.5 py-1 rounded-full uppercase tracking-wider mb-1 inline-block">MÜHENDİSLİK HESAPLAMA MOTORU</span>
                    <h3 class="text-lg sm:text-2xl font-black leading-tight">
                        Kompanzasyon, Kablo Kesiti & Servo Tork Hesaplayıcı
                    </h3>
                    <p class="text-xs sm:text-sm font-semibold text-slate-900 mt-0.5">
                        IEC standartlarında reaktif ceza, kablo gerilim düşümü ve motor güç hesabını tarayıcınızda 0 TL ile anında yapın.
                    </p>
                </div>
            </div>
            <a href="{SITE_URL}/hesaplama/" class="bg-slate-950 hover:bg-slate-900 text-white font-black text-xs sm:text-sm py-3.5 px-6 rounded-2xl transition shadow-xl whitespace-nowrap">
                Hesaplama Aracını Başlat ➔
            </a>
        </div>
    </section>

    <!-- Infinite Brand Ticker -->
    <section class="bg-white border-b border-slate-200 py-5 overflow-hidden mt-8">
        <div class="max-w-7xl mx-auto px-4 mb-2 text-center">
            <span class="text-[10px] font-black uppercase tracking-widest text-slate-400">Çözüm Ortağı Olduğumuz Dünya Standartlarında Markalar</span>
        </div>
        <div class="flex overflow-hidden">
            <div class="animate-marquee flex items-center gap-4 py-2">
                {brands_html}
            </div>
        </div>
    </section>

    <!-- Top Real Field Proof Section (User's Actual Projects) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 pt-14 pb-4">
        <div class="mb-8 flex flex-col sm:flex-row sm:items-end justify-between gap-4">
            <div>
                <span class="text-xs font-black text-emerald-700 uppercase tracking-widest block mb-1">✓ SAHADAN KANITLANMIŞ GERÇEK İŞLERİMİZ</span>
                <h2 class="text-2xl sm:text-3xl font-black text-slate-950">Sakarya &amp; Marmara Gerçek PLC, SCADA ve Makine Uygulamaları</h2>
                <p class="text-slate-600 text-sm mt-1">Stok görsel değil; bizzat kendi imalatımız ve sahada devreye aldığımız panolar ile operatör ekranları.</p>
            </div>
            <a href="{SITE_URL}/projeler/" class="text-sky-700 font-black text-xs sm:text-sm whitespace-nowrap hover:underline">Tüm Vaka Projeleri ➔</a>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
            <a href="{SITE_URL}/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-adapazari-soguk-hava-deposu-otomasyonu.webp" alt="Sakarya Adapazarı Soğuk Hava Deposu PLC Otomasyon Panosu" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="eager">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">Soğuk Hava Otomasyonu</span><h3 class="font-black text-slate-900 text-sm mt-1">OTS Soğuk Hava Deposu PLC &amp; SCADA Panosu</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-soguk-oda-plc-scada-otomasyon-panosu.webp" alt="Özşekerci Gıda 8 Odalı Soğuk Hava SCADA Ekranı" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="eager">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">SCADA &amp; Uzaktan Alarm</span><h3 class="font-black text-slate-900 text-sm mt-1">Özşekerci Gıda 8 Odalı SCADA Takip Sistemi</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/plc-otomasyon-sakarya-adapazari-endustriyel-scada/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-plc-otomasyon-boy-kesim-hmi.webp" alt="Sakarya PLC Otomasyon Otomatik Boy Kesim HMI Ekranı" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="eager">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">PLC &amp; HMI Yazılım</span><h3 class="font-black text-slate-900 text-sm mt-1">Otomatik Boy Kesim Makinesi HMI Kontrolü</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/plc-otomasyon-sakarya-adapazari-endustriyel-scada/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/adapazari-plc-enkoder-kalibrasyon-hmi.webp" alt="Adapazarı PLC Yüksek Hızlı Enkoder Kalibrasyon HMI" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="lazy">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">Enkoder &amp; Servo</span><h3 class="font-black text-slate-900 text-sm mt-1">Yüksek Hızlı Enkoder Kalibrasyon Paneli</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/makine-otomasyonu-sakarya-boy-kesim-kumas-sarim/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-makine-otomasyonu-kumas-sarim.webp" alt="Sakarya Makine Otomasyonu Kumaş Sarım ve Metraj Makinesi" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="lazy">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">Makine Otomasyonu</span><h3 class="font-black text-slate-900 text-sm mt-1">İkizler Tekstil Kumaş Sarım &amp; Metraj Hattı</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/makine-otomasyonu-sakarya-boy-kesim-kumas-sarim/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-plc-terazi-barkod-entegrasyon.webp" alt="Sakarya PLC Terazi ve Termal Barkod Yazıcı Entegrasyonu" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="lazy">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">PLC Veri Entegrasyonu</span><h3 class="font-black text-slate-900 text-sm mt-1">HANA Terazi &amp; Argox Barkod PLC Haberleşmesi</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/sakarya-elektrikci-makine-bakimci-ariza-tamiri.webp" alt="Elektrikçi Sakarya & Makine Bakımcı Adapazarı Geyve Kocaeli Pano Arıza" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="lazy">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">Elektrikçi &amp; Makine Bakımcı</span><h3 class="font-black text-slate-900 text-sm mt-1">Sakarya, Adapazarı, Geyve &amp; Kocaeli Acil Pano / Servo Bakım</h3></div>
            </a>
            <a href="{SITE_URL}/rehber/kantar-ve-tartim-otomasyonu-terazi-barkod-yazici-entegrasyonu/" class="bg-white rounded-2xl border border-slate-200 overflow-hidden hover:border-sky-500 hover:shadow-lg transition group">
                <img src="{SITE_URL}/assets/kantar-indikator-pc-ve-epson-fis-yazici-kurulumu.webp" alt="Tır Kantarı İndikatör, Otomasyon Yazılımı ve Fiş Yazıcı Saha Kurulumu" class="w-full h-48 object-cover group-hover:scale-105 transition duration-500" loading="lazy">
                <div class="p-4"><span class="text-[11px] font-black text-sky-700 uppercase">Kantar &amp; Tartım Otomasyonu</span><h3 class="font-black text-slate-900 text-sm mt-1">Tır Kantarı İndikatör, PC Yazılım &amp; Fiş Yazıcı Kurulumu</h3></div>
            </a>
        </div>

        <!-- Google Maps Konumu & Saha Servis Bölgesi (Geyve - Adapazarı - Sakarya - Kocaeli) -->
        <div class="mt-8 bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm grid grid-cols-1 lg:grid-cols-2 gap-6 items-center">
            <div>
                <span class="text-xs font-black text-sky-700 uppercase tracking-widest block mb-2">📍 HARİTA KONUMU &amp; 7/24 SAHA SERVİS AĞI</span>
                <h3 class="text-xl sm:text-2xl font-black text-slate-950 mb-3">Elektrikçi Sakarya &amp; Makine Bakımcı (Geyve • Adapazarı • Kocaeli)</h3>
                <p class="text-sm text-slate-600 font-medium leading-relaxed mb-4">
                    <strong>Merkez Adres:</strong> Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya<br>
                    <strong>Aynı Gün Saha Servisi:</strong> Sakarya (Geyve, Adapazarı, 1./2./3. OSB, Arifiye, Hendek, Akyazı), Düzce (OSB), Bolu, Kocaeli (İzmit, Kartepe, Gebze, Dilovası) ve İstanbul Anadolu/Avrupa sanayi bölgeleri.
                </p>
                <div class="flex flex-wrap gap-3">
                    <a href="https://www.google.com/maps/search/?api=1&query=Gazi+S%C3%BCleyman+Pa%C5%9Fa+Mah.+Hac%C4%B1+Mecit+Efendi+Sk.+No+8+Geyve+Sakarya" target="_blank" rel="noopener" class="bg-sky-600 hover:bg-sky-500 text-white font-black text-xs px-5 py-3 rounded-xl shadow transition">📍 Google Haritalar'da Konumu Aç ➔</a>
                    <a href="{SITE_URL}/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/" class="bg-slate-900 hover:bg-slate-800 text-white font-black text-xs px-5 py-3 rounded-xl transition">🔧 Makine Bakımcı &amp; Elektrikçi Sayfası</a>
                </div>
            </div>
            <div class="rounded-2xl overflow-hidden border border-slate-200 h-64 bg-slate-100">
                <iframe title="GKM Elektrik Geyve Sakarya Harita Konumu" src="https://maps.google.com/maps?q=Gazi%20S%C3%BCleyman%20Pa%C5%9Fa%20Mah.%20Hac%C4%B1%20Mecit%20Efendi%20Sk.%20No%208%20Geyve%20Sakarya&t=&z=14&ie=UTF8&iwloc=&output=embed" class="w-full h-full border-0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
            </div>
        </div>
    </section>

    <!-- 4 Core Service Pillars -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 py-16">
        <div class="mb-10 text-center">
            <span class="text-xs font-black text-sky-600 uppercase tracking-widest block mb-1">MÜHENDİSLİK DİSİPLİNLERİMİZ</span>
            <h2 class="text-2xl sm:text-4xl font-black text-slate-950">Fabrikalar ve Makine İmalatçıları İçin Çözümler</h2>
            <p class="text-slate-500 text-sm max-w-2xl mx-auto mt-2">Aradığınız mühendislik alanına tıklayarak hazır vaka analizlerini ve teknik rehberleri inceleyebilirsiniz.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            
            <a href="{SITE_URL}/makine-otomasyonu/" class="bg-white p-6 rounded-2xl border border-slate-200 hover:border-sky-500 hover:shadow-xl transition flex flex-col justify-between group">
                <div>
                    <div class="h-36 rounded-xl overflow-hidden mb-4 bg-slate-900">
                        <img src="{SITE_URL}/assets/gkm_servo_motor_motion.webp" alt="Makine Otomasyonu" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
                    </div>
                    <h3 class="text-lg font-black text-slate-900 mb-2 group-hover:text-sky-600 transition">Makine Otomasyonu</h3>
                    <p class="text-slate-600 text-xs leading-relaxed mb-4 font-medium">
                        Elektronik kamlama, çok eksenli servo senkronizasyonu, hat revizyonları ve paketleme/dolum makineleri yazılımı.
                    </p>
                </div>
                <span class="text-sky-600 text-xs font-black flex items-center gap-1 group-hover:translate-x-1 transition">Rehberleri İncele ➔</span>
            </a>

            <a href="{SITE_URL}/plc-scada-yazilim/" class="bg-white p-6 rounded-2xl border border-slate-200 hover:border-sky-500 hover:shadow-xl transition flex flex-col justify-between group">
                <div>
                    <div class="h-36 rounded-xl overflow-hidden mb-4 bg-slate-900">
                        <img src="{SITE_URL}/assets/gkm_scada_iot_istasyon.webp" alt="PLC & SCADA" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
                    </div>
                    <h3 class="text-lg font-black text-slate-900 mb-2 group-hover:text-sky-600 transition">PLC & SCADA Yazılım</h3>
                    <p class="text-slate-600 text-xs leading-relaxed mb-4 font-medium">
                        Siemens TIA SCL, Beckhoff TwinCAT, WinCC/Ignition SCADA ve Modbus/MQTT Endüstriyel IoT veri toplama.
                    </p>
                </div>
                <span class="text-sky-600 text-xs font-black flex items-center gap-1 group-hover:translate-x-1 transition">Rehberleri İncele ➔</span>
            </a>

            <a href="{SITE_URL}/pcb-elektronik-tasarim/" class="bg-white p-6 rounded-2xl border border-slate-200 hover:border-sky-500 hover:shadow-xl transition flex flex-col justify-between group">
                <div>
                    <div class="h-36 rounded-xl overflow-hidden mb-4 bg-slate-900">
                        <img src="{SITE_URL}/assets/gkm_pcb_stm32_emc.webp" alt="Özel PCB" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
                    </div>
                    <h3 class="text-lg font-black text-slate-900 mb-2 group-hover:text-sky-600 transition">Özel PCB & Gömülü</h3>
                    <p class="text-slate-600 text-xs leading-relaxed mb-4 font-medium">
                        Çok katmanlı endüstriyel PCB tasarımı, STM32/ESP32 gömülü yazılım, optokuplör izolasyonlu I/O kartları.
                    </p>
                </div>
                <span class="text-sky-600 text-xs font-black flex items-center gap-1 group-hover:translate-x-1 transition">Rehberleri İncele ➔</span>
            </a>

            <a href="{SITE_URL}/elektrik-panosu-salt/" class="bg-white p-6 rounded-2xl border border-slate-200 hover:border-sky-500 hover:shadow-xl transition flex flex-col justify-between group">
                <div>
                    <div class="h-36 rounded-xl overflow-hidden mb-4 bg-slate-900">
                        <img src="{SITE_URL}/assets/gkm_harmonik_kompanzasyon_panosu.webp" alt="Pano İmalatı" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
                    </div>
                    <h3 class="text-lg font-black text-slate-900 mb-2 group-hover:text-sky-600 transition">Pano İmalatı & Şalt</h3>
                    <p class="text-slate-600 text-xs leading-relaxed mb-4 font-medium">
                        Tip testli ADP ana dağıtım, MCC sürücü panoları, de-tuned %7 reaktörlü harmonik kompanzasyon panoları.
                    </p>
                </div>
                <span class="text-sky-600 text-xs font-black flex items-center gap-1 group-hover:translate-x-1 transition">Rehberleri İncele ➔</span>
            </a>

        </div>
    </section>

    <!-- Real Project Showcase Carousel -->
    <section class="bg-slate-100 py-14 border-y border-slate-200 overflow-hidden">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 mb-6 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
            <div>
                <span class="text-xs font-black text-sky-600 uppercase tracking-widest block">GERÇEK İMALAT & SAHA ÇÖZÜMLERİMİZ</span>
                <h3 class="text-xl sm:text-2xl font-black text-slate-900">Gökmen Elektrik Proje Galerisi & Referanslar</h3>
            </div>
            <div class="flex items-center gap-3">
                <a href="{SITE_URL}/projeler/" class="bg-sky-600 hover:bg-sky-700 text-white text-xs font-bold py-2 px-4 rounded-xl shadow transition">
                    Tüm Vaka Analizleri ➔
                </a>
            </div>
        </div>

        <div class="max-w-7xl mx-auto px-4 sm:px-6 overflow-x-auto pb-4 scrollbar-none">
            <div class="flex gap-5 w-max">
                {project_cards_html}
            </div>
        </div>
    </section>

    <!-- Daily Technical Blog & Client Presentation Feed -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-16 flex-1 w-full">
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-10 pb-4 border-b border-slate-200">
            <div>
                <span class="text-xs font-black text-sky-600 uppercase tracking-widest block mb-1">PROGRAMMATIC ENGINEERING BLOG</span>
                <h2 class="text-2xl sm:text-3xl font-black text-slate-950">Günlük Teknik Rehberler & Mühendislik Vaka Analizleri</h2>
            </div>
            <span class="bg-sky-100 text-sky-900 font-extrabold text-xs px-3.5 py-1.5 rounded-full border border-sky-300">
                ⚡ 7/24 Otomatik Güncellenir
            </span>
        </div>

        <!-- Filter Badges -->
        <div class="flex flex-wrap items-center gap-2 mb-8 text-xs font-bold">
            <span class="bg-slate-900 text-white px-4 py-2 rounded-full cursor-pointer">Tüm Konular ({len(articles)})</span>
            <a href="{SITE_URL}/makine-otomasyonu/" class="bg-white hover:bg-slate-100 text-slate-700 border border-slate-300 px-4 py-2 rounded-full transition">⚙️ Makine Otomasyonu</a>
            <a href="{SITE_URL}/plc-scada-yazilim/" class="bg-white hover:bg-slate-100 text-slate-700 border border-slate-300 px-4 py-2 rounded-full transition">💻 PLC & SCADA</a>
            <a href="{SITE_URL}/pcb-elektronik-tasarim/" class="bg-white hover:bg-slate-100 text-slate-700 border border-slate-300 px-4 py-2 rounded-full transition">⚡ PCB Tasarımı</a>
            <a href="{SITE_URL}/elektrik-panosu-salt/" class="bg-white hover:bg-slate-100 text-slate-700 border border-slate-300 px-4 py-2 rounded-full transition">🛡️ Pano & Şalt</a>
            <a href="{SITE_URL}/projeler/" class="bg-sky-50 text-sky-700 border border-sky-300 px-4 py-2 rounded-full transition">🏭 Vaka Analizleri</a>
        </div>

        <!-- Grid of Articles -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
            {cards_html}
        </div>
    </main>

    <!-- Bottom Conversion Banner -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 pb-16">
        <div class="bg-gradient-to-r from-[#001c30] to-[#00111f] rounded-3xl p-8 sm:p-12 text-white shadow-xl relative overflow-hidden border border-sky-900">
            <div class="max-w-2xl">
                <span class="bg-sky-500 text-slate-950 font-black text-xs px-3 py-1 rounded-full uppercase mb-4 inline-block">MÜHENDİSLİK DANIŞMANLIĞI</span>
                <h3 class="text-2xl sm:text-3xl font-black mb-3">Fabrikanız veya Yeni Makinanız İçin Proje Danışın</h3>
                <p class="text-slate-300 text-sm leading-relaxed mb-6 font-medium">
                    Projenizin elektrik şemasını, pano malzeme listesini veya PCB gerber çizimini WhatsApp hattımıza gönderin; mühendislerimiz teknik incelemeyi yapıp 2 saat içinde fiyatlandırsın.
                </p>
                <div class="flex flex-wrap items-center gap-3">
                    <a href="https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote('Merhaba GKM Elektrik, projemizin detaylarını paylaşmak ve teklif almak istiyoruz.')}" target="_blank" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm py-3.5 px-6 rounded-2xl transition flex items-center gap-2 shadow-lg shadow-emerald-500/20">
                        <span>💬 WhatsApp'tan Şema & Liste Gönder</span>
                    </a>
                    <a href="tel:{WHATSAPP_PHONE}" class="bg-white/10 hover:bg-white/20 text-white font-bold text-xs sm:text-sm py-3.5 px-6 rounded-2xl border border-white/20 transition">
                        📞 Doğrudan Ara: {PHONE_DISPLAY}
                    </a>
                </div>
            </div>
        </div>
    </section>

    <!-- Global Fullscreen Image Lightbox Modal -->
    <div id="lightbox-modal" class="fixed inset-0 bg-slate-950/95 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeLightbox()">
        <div class="max-w-5xl w-full max-h-[90vh] flex flex-col items-center justify-center relative" onclick="event.stopPropagation()">
            <button onclick="closeLightbox()" class="absolute -top-12 right-0 text-white hover:text-sky-400 text-2xl font-black">✕ Kapat</button>
            <img id="lightbox-img" src="" alt="Büyütülmüş Detay Görünümü" class="max-w-full max-h-[80vh] rounded-2xl object-contain shadow-2xl border border-white/20">
            <p id="lightbox-caption" class="text-white text-xs sm:text-sm font-bold mt-4 text-center"></p>
        </div>
    </div>

    <!-- Marquee Project Interior Deep Dive Modal -->
    <div id="marquee-modal" class="fixed inset-0 bg-slate-950/80 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeMarqueeModal()">
        <div class="bg-white rounded-3xl p-6 sm:p-10 max-w-3xl w-full max-h-[90vh] overflow-y-auto border border-slate-200 shadow-2xl relative" onclick="event.stopPropagation()">
            <button onclick="closeMarqueeModal()" class="absolute top-6 right-6 text-slate-400 hover:text-slate-800 text-2xl font-black">✕</button>
            <div id="marquee-modal-content">
                <!-- Dynamically filled -->
            </div>
        </div>
    </div>

    <!-- Brand Partner Capabilities & Integration Modal -->
    <div id="brand-modal" class="fixed inset-0 bg-slate-950/80 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeBrandModal()">
        <div class="bg-white rounded-3xl p-6 sm:p-10 max-w-2xl w-full max-h-[90vh] overflow-y-auto border border-slate-200 shadow-2xl relative" onclick="event.stopPropagation()">
            <button onclick="closeBrandModal()" class="absolute top-6 right-6 text-slate-400 hover:text-slate-800 text-2xl font-black">✕</button>
            <div id="brand-modal-content">
                <!-- Dynamically filled -->
            </div>
        </div>
    </div>

    <!-- Free Engineering Tools & OSB Service Regions Hub (Direct Homepage Internal Linking) -->
    <section class="max-w-7xl mx-auto px-4 sm:px-6 py-10 space-y-8">
        <div class="bg-gradient-to-br from-[#001c30] to-slate-900 text-white rounded-3xl p-6 sm:p-10 border border-sky-900/50 shadow-xl">
            <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-6">
                <div>
                    <span class="text-xs font-extrabold uppercase tracking-wider text-amber-400">📐 Ücretsiz Saha Araçları (0 TL)</span>
                    <h2 class="text-2xl sm:text-3xl font-black mt-1">Mühendislik Hesaplama Araçları</h2>
                    <p class="text-slate-300 text-sm mt-1">Pano, motor, soğuk oda ve kompanzasyon seçimleriniz için anlık hesaplayıcılar.</p>
                </div>
                <a href="{SITE_URL}/hesaplama/" class="text-xs font-bold text-sky-300 hover:text-white underline">Tüm Hesaplayıcıları Aç ➔</a>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                <a href="{SITE_URL}/arac/motor-akimi-ve-sigorta-hesaplama/" class="bg-white/10 hover:bg-white/15 border border-white/10 rounded-2xl p-5 transition block">
                    <div class="text-amber-400 font-black text-sm mb-1">⚡ Motor Akımı &amp; Sigorta Seçimi</div>
                    <p class="text-xs text-slate-300 leading-relaxed">3 faz / 1 faz kW değerine göre Amper, termik şalter, kontaktör ve kablo kesiti hesabı.</p>
                </a>
                <a href="{SITE_URL}/arac/soguk-oda-kapasite-hesaplama/" class="bg-white/10 hover:bg-white/15 border border-white/10 rounded-2xl p-5 transition block">
                    <div class="text-sky-300 font-black text-sm mb-1">❄️ Soğuk Oda Kapasite (kW / BTU)</div>
                    <p class="text-xs text-slate-300 leading-relaxed">Depo hacmi (m³) ve hedef sıcaklığa göre soğutma gücü ve enerji tasarrufu hesabı.</p>
                </a>
                <a href="{SITE_URL}/arac/kompanzasyon-kvar-hesaplama/" class="bg-white/10 hover:bg-white/15 border border-white/10 rounded-2xl p-5 transition block">
                    <div class="text-emerald-300 font-black text-sm mb-1">🔋 Kompanzasyon kVAr &amp; Ceza Riski</div>
                    <p class="text-xs text-slate-300 leading-relaxed">Mevcut cos φ değerine göre gereken kVAr kondansatör gücü ve reaktif ceza analizi.</p>
                </a>
            </div>
        </div>

        <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-5">
                <div>
                    <h2 class="text-xl sm:text-2xl font-black text-slate-950">Sakarya, Marmara &amp; Batı Karadeniz OSB Hizmet Bölgeleri</h2>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1">Otomasyon Sakarya merkezli ekibimizle yerinde keşif, pano imalatı ve PLC/SCADA devreye alma.</p>
                </div>
                <a href="{SITE_URL}/hizmet-bolgeleri/" class="bg-sky-600 hover:bg-sky-500 text-white text-xs font-bold px-4 py-2.5 rounded-xl transition whitespace-nowrap">📍 Tüm 14 Bölgeyi Gör ➔</a>
            </div>
            <div class="flex flex-wrap gap-2">
                <a href="{SITE_URL}/bolge/adapazari-otomasyon-elektrik-pano/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Adapazarı &amp; 1. OSB</a>
                <a href="{SITE_URL}/bolge/geyve-elektrikci-soguk-hava-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Geyve Elektrikçi &amp; Soğuk Hava</a>
                <a href="{SITE_URL}/bolge/arifiye-makine-otomasyonu-plc-scada/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Arifiye OSB Makine Otomasyonu</a>
                <a href="{SITE_URL}/bolge/hendek-osb-fabrika-otomasyon-pano-imalati/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Hendek 2. OSB Pano &amp; SCADA</a>
                <a href="{SITE_URL}/bolge/ferizli-sogutma-makine-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Ferizli &amp; Söğütlü OSB</a>
                <a href="{SITE_URL}/bolge/pamukova-soguk-hava-kantar-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Pamukova Soğuk Hava &amp; Kantar</a>
                <a href="{SITE_URL}/bolge/kocaeli-gebze-plc-scada-pano-imalati/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Kocaeli / Gebze (GOSB)</a>
                <a href="{SITE_URL}/bolge/duzce-tekstil-boyahane-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Düzce Tekstil &amp; Boyahane</a>
                <a href="{SITE_URL}/bolge/bolu-soguk-hava-tekstil-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Bolu OSB &amp; Gerede</a>
                <a href="{SITE_URL}/bolge/bursa-makine-otomasyonu-servo-plc/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Bursa (DOSAB / NOSAB)</a>
                <a href="{SITE_URL}/bolge/istanbul-anadolu-tuzla-otomasyon-pano/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">İstanbul Tuzla &amp; İMES</a>
                <a href="{SITE_URL}/bolge/bilecik-bozuyuk-fabrika-otomasyon-pano/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Bilecik &amp; Bozüyük OSB</a>
                <a href="{SITE_URL}/bolge/tekirdag-corlu-cerkezkoy-otomasyon/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Çorlu &amp; Çerkezköy OSB</a>
                <a href="{SITE_URL}/bolge/eskisehir-osb-makine-scada-otomasyonu/" class="text-xs font-bold px-3.5 py-2 rounded-xl bg-slate-100 hover:bg-sky-100 text-slate-800 hover:text-sky-900 transition">Eskişehir OSB</a>
            </div>
        </div>
    </section>

    {footer}

    <!-- Interactive Inspection Modals Logic -->
    <script>
    const MARQUEE_DATA = {json.dumps(MARQUEE_PROJECTS, ensure_ascii=False)};
    const BRAND_DATA = {json.dumps(BRAND_LOGOS, ensure_ascii=False)};
    const SITE_URL = "{SITE_URL}";
    const WHATSAPP_PHONE = "{WHATSAPP_PHONE}";

    function openLightbox(imgSrc, caption) {{
        document.getElementById('lightbox-img').src = imgSrc;
        document.getElementById('lightbox-caption').innerText = caption;
        document.getElementById('lightbox-modal').classList.remove('hidden');
    }}

    function closeLightbox() {{
        document.getElementById('lightbox-modal').classList.add('hidden');
    }}

    function openMarqueeModal(projId) {{
        const p = MARQUEE_DATA.find(x => x.id === projId);
        if (!p) return;

        const compTags = (p.components || []).map(c => `<span class="bg-slate-100 text-slate-800 text-xs font-bold px-3 py-1.5 rounded-xl border border-slate-200">${{c}}</span>`).join(' ');
        const waText = encodeURIComponent(`Merhaba GKM Elektrik, '${{p.title}}' projenizin pano içi teknik yerleşimi ve şeması hakkında bilgi almak istiyorum.`);
        const waLink = `https://wa.me/${{WHATSAPP_PHONE}}?text=${{waText}}`;

        document.getElementById('marquee-modal-content').innerHTML = `
            <div class="flex items-center gap-2 mb-2">
                <span class="bg-sky-600 text-white text-[10px] font-black px-3 py-1 rounded-full uppercase">${{p.tag}}</span>
                <span class="text-xs font-bold text-slate-400">⚡ IEC 61439 Standartları</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-slate-950 mb-4">${{p.title}}</h2>

            <div class="h-60 rounded-2xl overflow-hidden mb-4 bg-slate-900 cursor-pointer relative group" onclick="openLightbox('${{p.img.startsWith('http') ? p.img : SITE_URL + '/' + p.img}}', '${{p.title}}')">
                <img src="${{p.img.startsWith('http') ? p.img : SITE_URL + '/' + p.img}}" alt="${{p.title}}" class="w-full h-full object-cover">
                <span class="absolute bottom-3 right-3 bg-slate-950/85 text-white text-xs font-bold px-3 py-1.5 rounded-xl border border-white/20 backdrop-blur-sm">🔍 Ana Fotoğrafı Büyüt</span>
            </div>
            ${{p.extra_images && p.extra_images.length > 0 ? `
            <div class="mb-4">
                <span class="text-[11px] font-black uppercase text-slate-500 tracking-wider block mb-2">📸 Saha, HMI Arayüz & Donanım Fotoğrafları:</span>
                <div class="flex flex-wrap gap-2">
                    ${{p.extra_images.map(img => `<div class="h-20 w-28 rounded-xl overflow-hidden bg-slate-900 cursor-pointer border border-slate-300 hover:border-sky-500 shadow-sm relative group" onclick="openLightbox('${{img.startsWith('http') ? img : SITE_URL + '/' + img}}', '${{p.title}}')"><img src="${{img.startsWith('http') ? img : SITE_URL + '/' + img}}" alt="${{p.title}}" class="w-full h-full object-cover group-hover:scale-105 transition"><span class="absolute bottom-1 right-1 bg-black/80 text-[9px] text-white px-1 rounded font-bold">🔍 Büyüt</span></div>`).join('')}}
                </div>
            </div>` : ''}}

            <div class="space-y-4 mb-6 text-xs sm:text-sm text-slate-700 leading-relaxed font-medium">
                <div class="p-4 bg-sky-50 rounded-2xl border border-sky-200">
                    <h4 class="font-black text-sky-950 text-sm mb-1">🏗️ Pano Karkası & Mekanik Mimari</h4>
                    <p>${{p.specs}}</p>
                </div>
                <div class="p-4 bg-slate-50 rounded-2xl border border-slate-200">
                    <h4 class="font-black text-slate-900 text-sm mb-1">🔌 Pano İçi Kablaj, Klemens & İletken Düzeni</h4>
                    <p>${{p.interior}}</p>
                </div>
            </div>

            <div class="mb-6">
                <h4 class="text-xs font-black uppercase text-slate-400 tracking-wider mb-2">Entegre Edilen Ana Ekipman & Donanımlar:</h4>
                <div class="flex flex-wrap gap-2">
                    ${{compTags}}
                </div>
            </div>

            <div class="pt-4 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-4">
                <a href="${{waLink}}" target="_blank" class="w-full sm:w-auto bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm py-3 px-6 rounded-2xl transition flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/20">
                    <span>💬 Benzer Pano / Proje İçin Teklif Al</span>
                </a>
                <a href="${{SITE_URL}}/projeler/" class="text-xs font-bold text-sky-600 hover:text-sky-700">
                    Tüm Projeleri İncele ➔
                </a>
            </div>
        `;
        document.getElementById('marquee-modal').classList.remove('hidden');
    }}

    function closeMarqueeModal() {{
        document.getElementById('marquee-modal').classList.add('hidden');
    }}

    function openBrandModal(brandId) {{
        const b = BRAND_DATA.find(x => x.id === brandId);
        if (!b) return;

        const srvHtml = (b.services || []).map(s => `<li class="flex items-center gap-2 text-xs font-semibold text-slate-700"><span class="text-sky-500 font-bold">✔</span> ${{s}}</li>`).join('');
        const waText = encodeURIComponent(`Merhaba GKM Elektrik, tesisimizdeki ${{b.name}} sistemleri ve pano tedariği için görüşmek istiyoruz.`);
        const waLink = `https://wa.me/${{WHATSAPP_PHONE}}?text=${{waText}}`;

        document.getElementById('brand-modal-content').innerHTML = `
            <div class="flex items-center justify-between pb-4 border-b border-slate-100 mb-6">
                <div class="flex items-center gap-4">
                    <div class="h-14 w-32 bg-slate-50 border border-slate-200 rounded-2xl flex items-center justify-center p-2">
                        <img src="${{SITE_URL}}/assets/brands/${{b.file}}" alt="${{b.name}} Logo" class="max-h-8 max-w-full object-contain">
                    </div>
                    <div>
                        <h3 class="text-xl font-black text-slate-900">${{b.name}}</h3>
                        <p class="text-xs text-sky-600 font-bold">${{b.tagline}}</p>
                    </div>
                </div>
            </div>

            <div class="space-y-4 mb-6">
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed font-medium">
                    ${{b.desc}}
                </p>
                <div class="bg-slate-50 p-4 rounded-2xl border border-slate-200">
                    <h4 class="text-xs font-black uppercase text-slate-400 tracking-wider mb-3">GKM Elektrik ${{b.name}} Mühendislik Yetkinlikleri:</h4>
                    <ul class="space-y-2">
                        ${{srvHtml}}
                    </ul>
                </div>
                ${{b.guide_slug ? `
                <div class="p-3 bg-sky-50 rounded-xl border border-sky-200 flex items-center justify-between">
                    <div>
                        <span class="text-[10px] font-black uppercase text-sky-600">İlgili Teknik Rehber</span>
                        <div class="text-xs font-bold text-slate-900">${{b.guide_title}}</div>
                    </div>
                    <a href="${{SITE_URL}}/rehber/${{b.guide_slug}}/" class="bg-sky-600 hover:bg-sky-700 text-white text-[11px] font-bold py-1.5 px-3 rounded-lg shadow transition whitespace-nowrap">
                        Rehberi Oku ➔
                    </a>
                </div>` : ''}}
            </div>

            <div class="pt-4 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-3">
                <a href="${{waLink}}" target="_blank" class="w-full sm:w-auto bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs py-3 px-5 rounded-xl transition flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/20">
                    <span>💬 ${{b.name}} Çözümleri İçin Teklif Al</span>
                </a>
                <a href="https://gkmelektrik.com" target="_blank" class="text-xs font-bold text-slate-600 hover:text-sky-600 flex items-center gap-1">
                    <span>🛒 gkmelektrik.com Mağazası</span> ➔
                </a>
            </div>
        `;
        document.getElementById('brand-modal').classList.remove('hidden');
    }}

    function closeBrandModal() {{
        document.getElementById('brand-modal').classList.add('hidden');
    }}

    // Close modals on Escape key
    document.addEventListener('keydown', function(e) {{
        if (e.key === 'Escape') {{
            closeLightbox();
            closeMarqueeModal();
            closeBrandModal();
        }}
    }});
    </script>
</body>
</html>
    """
    return full_html


def build_category_page(cat_key, articles):
    cat_info = CATEGORIES[cat_key]
    cat_articles = [a for a in articles if a["category"] == cat_key]
    header = get_base_header(active_nav=cat_key)
    footer = get_base_footer()

    cards_html = ""
    for a in cat_articles:
        card_img = get_topic_image(a)
        cards_html += f"""
        <article class="bg-white rounded-2xl border border-slate-200 hover:border-sky-500 transition-all duration-300 hover:shadow-xl hover:-translate-y-1 flex flex-col justify-between overflow-hidden group">
            <div class="h-44 bg-slate-900 relative overflow-hidden">
                <img src="{SITE_URL}/{card_img}" alt="{a['title']}" class="w-full h-full object-cover opacity-90 group-hover:scale-105 group-hover:opacity-100 transition duration-500">
                <div class="absolute inset-0 bg-gradient-to-t from-slate-950/80 via-transparent to-transparent"></div>
                <span class="absolute bottom-3 left-3 bg-white text-slate-900 font-extrabold text-[10px] px-3 py-1 rounded-full uppercase shadow">
                    {cat_info['title']}
                </span>
            </div>

            <div class="p-6 flex-1 flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between text-xs font-bold text-slate-400 mb-2">
                        <span class="text-sky-600 font-extrabold">⏱️ {a.get('reading_time', '7 dk')}</span>
                        <span>📅 {a.get('date', 'Güncel')}</span>
                    </div>

                    <h3 class="text-base sm:text-lg font-black text-slate-900 leading-snug group-hover:text-sky-600 transition mb-3">
                        <a href="{SITE_URL}/rehber/{a['slug']}/">{a['title']}</a>
                    </h3>

                    <p class="text-slate-600 text-xs sm:text-sm line-clamp-3 leading-relaxed mb-6 font-medium">
                        {a['summary']}
                    </p>
                </div>

                <div class="pt-4 border-t border-slate-100 flex items-center justify-between">
                    <span class="text-[11px] font-semibold text-slate-500">🎯 {a.get('target_audience', 'Mühendisler')}</span>
                    <a href="{SITE_URL}/rehber/{a['slug']}/" class="text-sky-600 hover:text-sky-700 font-bold text-xs flex items-center gap-1 group-hover:translate-x-1 transition">
                        <span>Teknik Analizi İncele</span> ➔
                    </a>
                </div>
            </div>
        </article>
        """

    cat_title_tag = (
        "Makine Otomasyonu | Özel Makine, Servo, PLC &amp; HMI Yazılım Çözümleri | GKM Elektrik"
        if cat_key == "makine-otomasyonu"
        else f"{cat_info['title']} | Sakarya, Kocaeli, İstanbul &amp; Türkiye Geneli | GKM Elektrik"
    )
    cat_extra_seo = ""
    if cat_key == "makine-otomasyonu":
        cat_extra_seo = """
        <section class="mt-12 bg-white rounded-3xl border border-slate-200 p-6 sm:p-10 shadow-sm space-y-5">
            <h2 class="text-2xl font-black text-slate-950">Makine Otomasyonu: Neden Özel PLC &amp; Servo Mimari Tercih Edilmelidir?</h2>
            <p class="text-sm sm:text-base text-slate-700 leading-relaxed">
                Özel üretim makinelerinde (boy kesim, paketleme, dolum, kumaş sarım, pres besleme ve CNC hatları) hız ve fire oranını belirleyen temel faktör; <strong>servo sürücü, enkoder ve PLC haberleşme senkronizasyonudur</strong>. GKM Elektrik olarak Türkiye genelindeki makine imalatçılarına (OEM) ve fabrikalara Siemens, Beckhoff TwinCAT 3, Delta ve Schneider tabanlı anahtar teslim makine otomasyonu kuruyoruz.
            </p>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-2">
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <h3 class="font-black text-slate-900 text-sm mb-1">1. Elektronik Kam &amp; Servo Senkron</h3>
                    <p class="text-xs text-slate-600 leading-relaxed">Mekanik dişli ve kamları ortadan kaldıran, milisaniye altı EtherCAT / PROFINET çok eksenli hareket kontrolü.</p>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <h3 class="font-black text-slate-900 text-sm mb-1">2. Türkçe Operatör HMI &amp; Reçete</h3>
                    <p class="text-xs text-slate-600 leading-relaxed">Tek tuşla ürün boyu/hızı değiştirme, adım adım Türkçe arıza teşhis ekranı ve üretim sayacı.</p>
                </div>
                <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
                    <h3 class="font-black text-slate-900 text-sm mb-1">3. Pano İmalatı &amp; Sahada Devreye Alma</h3>
                    <p class="text-xs text-slate-600 leading-relaxed">EPLAN şema çizimi, CE / ISO 13849-1 emniyet devresi ve Türkiye geneli yerinde kurulum garantisi.</p>
                </div>
            </div>
        </section>"""

    return f"""<!DOCTYPE html>
<html lang="tr" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{cat_title_tag}</title>
    <meta name="description" content="{cat_info['desc']}">
    <meta name="keywords" content="{cat_info['title']}, sakarya otomasyon, adapazarı otomasyon, gkm elektrik, sakarya plc scada, endüstriyel pano imalatı">
    <meta property="og:image" content="{SITE_URL}/{cat_info['img']}">
    <link rel="icon" href="{SITE_URL}/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="192x192" href="{SITE_URL}/assets/favicon-192.png">
    <link rel="apple-touch-icon" href="{SITE_URL}/assets/apple-touch-icon.png">
    <link rel="canonical" href="{SITE_URL}/{cat_key}/">
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "BreadcrumbList",
          "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": "{SITE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "{cat_info['title']}", "item": "{SITE_URL}/{cat_key}/"}}
          ]
        }},
        {{
          "@type": "CollectionPage",
          "name": "{cat_info['title']} | GKM Elektrik & Mühendislik",
          "description": "{cat_info['desc']}",
          "url": "{SITE_URL}/{cat_key}/",
          "publisher": {{
            "@type": "Organization",
            "name": "GKM Elektrik & Mühendislik",
            "url": "{SITE_URL}",
            "sameAs": [
              "https://gkmelektrik.com",
              "https://github.com/gokmen-54",
              "https://dev.to/mustafa_gkmen_d2f5ffd402",
              "https://medium.com/@mgokmen842"
            ]
          }}
        }}
      ]
    }}
    </script>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
        body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    </style>
</head>
<body class="bg-slate-50 text-slate-800 font-sans antialiased selection:bg-sky-500 selection:text-white min-h-screen flex flex-col justify-between">

    {header}

    <section class="py-14 border-b border-sky-950 bg-gradient-to-br from-[#001c30] to-[#00111f] text-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6">
            <span class="text-xs font-black text-sky-400 uppercase tracking-widest block mb-2">{cat_info['icon']} UZMANLIK ALANIMIZ</span>
            <h1 class="text-3xl sm:text-4xl font-black text-white mb-4">{cat_info['title']}</h1>
            <p class="text-slate-300 text-sm sm:text-base max-w-3xl leading-relaxed font-medium">
                {cat_info['desc']}
            </p>
        </div>
    </section>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 py-12 flex-1 w-full">
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-8">
            {cards_html}
        </div>
        {cat_extra_seo}
    </main>

    <!-- Global Fullscreen Image Lightbox Modal -->
    <div id="lightbox-modal" class="fixed inset-0 bg-slate-950/95 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeLightbox()">
        <div class="max-w-5xl w-full max-h-[90vh] flex flex-col items-center justify-center relative" onclick="event.stopPropagation()">
            <button onclick="closeLightbox()" class="absolute -top-12 right-0 text-white hover:text-sky-400 text-2xl font-black">✕ Kapat</button>
            <img id="lightbox-img" src="" alt="Büyütülmüş Detay Görünümü" class="max-w-full max-h-[80vh] rounded-2xl object-contain shadow-2xl border border-white/20">
            <p id="lightbox-caption" class="text-white text-xs sm:text-sm font-bold mt-4 text-center"></p>
        </div>
    </div>

    <!-- Marquee Project Interior Deep Dive Modal -->
    <div id="marquee-modal" class="fixed inset-0 bg-slate-950/80 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeMarqueeModal()">
        <div class="bg-white rounded-3xl p-6 sm:p-10 max-w-3xl w-full max-h-[90vh] overflow-y-auto border border-slate-200 shadow-2xl relative" onclick="event.stopPropagation()">
            <button onclick="closeMarqueeModal()" class="absolute top-6 right-6 text-slate-400 hover:text-slate-800 text-2xl font-black">✕</button>
            <div id="marquee-modal-content">
                <!-- Dynamically filled -->
            </div>
        </div>
    </div>

    <!-- Brand Partner Capabilities & Integration Modal -->
    <div id="brand-modal" class="fixed inset-0 bg-slate-950/80 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeBrandModal()">
        <div class="bg-white rounded-3xl p-6 sm:p-10 max-w-2xl w-full max-h-[90vh] overflow-y-auto border border-slate-200 shadow-2xl relative" onclick="event.stopPropagation()">
            <button onclick="closeBrandModal()" class="absolute top-6 right-6 text-slate-400 hover:text-slate-800 text-2xl font-black">✕</button>
            <div id="brand-modal-content">
                <!-- Dynamically filled -->
            </div>
        </div>
    </div>

    {footer}

    <!-- Interactive Inspection Modals Logic -->
    <script>
    const MARQUEE_DATA = {json.dumps(MARQUEE_PROJECTS, ensure_ascii=False)};
    const BRAND_DATA = {json.dumps(BRAND_LOGOS, ensure_ascii=False)};
    const SITE_URL = "{SITE_URL}";
    const WHATSAPP_PHONE = "{WHATSAPP_PHONE}";

    function openLightbox(imgSrc, caption) {{
        document.getElementById('lightbox-img').src = imgSrc;
        document.getElementById('lightbox-caption').innerText = caption;
        document.getElementById('lightbox-modal').classList.remove('hidden');
    }}

    function closeLightbox() {{
        document.getElementById('lightbox-modal').classList.add('hidden');
    }}

    function openMarqueeModal(projId) {{
        const p = MARQUEE_DATA.find(x => x.id === projId);
        if (!p) return;

        const compTags = (p.components || []).map(c => `<span class="bg-slate-100 text-slate-800 text-xs font-bold px-3 py-1.5 rounded-xl border border-slate-200">${{c}}</span>`).join(' ');
        const waText = encodeURIComponent(`Merhaba GKM Elektrik, '${{p.title}}' projenizin pano içi teknik yerleşimi ve şeması hakkında bilgi almak istiyorum.`);
        const waLink = `https://wa.me/${{WHATSAPP_PHONE}}?text=${{waText}}`;

        document.getElementById('marquee-modal-content').innerHTML = `
            <div class="flex items-center gap-2 mb-2">
                <span class="bg-sky-600 text-white text-[10px] font-black px-3 py-1 rounded-full uppercase">${{p.tag}}</span>
                <span class="text-xs font-bold text-slate-400">⚡ IEC 61439 Standartları</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-slate-950 mb-4">${{p.title}}</h2>

            <div class="h-60 rounded-2xl overflow-hidden mb-4 bg-slate-900 cursor-pointer relative group" onclick="openLightbox('${{p.img.startsWith('http') ? p.img : SITE_URL + '/' + p.img}}', '${{p.title}}')">
                <img src="${{p.img.startsWith('http') ? p.img : SITE_URL + '/' + p.img}}" alt="${{p.title}}" class="w-full h-full object-cover">
                <span class="absolute bottom-3 right-3 bg-slate-950/85 text-white text-xs font-bold px-3 py-1.5 rounded-xl border border-white/20 backdrop-blur-sm">🔍 Ana Fotoğrafı Büyüt</span>
            </div>
            ${{p.extra_images && p.extra_images.length > 0 ? `
            <div class="mb-4">
                <span class="text-[11px] font-black uppercase text-slate-500 tracking-wider block mb-2">📸 Saha, HMI Arayüz & Donanım Fotoğrafları:</span>
                <div class="flex flex-wrap gap-2">
                    ${{p.extra_images.map(img => `<div class="h-20 w-28 rounded-xl overflow-hidden bg-slate-900 cursor-pointer border border-slate-300 hover:border-sky-500 shadow-sm relative group" onclick="openLightbox('${{img.startsWith('http') ? img : SITE_URL + '/' + img}}', '${{p.title}}')"><img src="${{img.startsWith('http') ? img : SITE_URL + '/' + img}}" alt="${{p.title}}" class="w-full h-full object-cover group-hover:scale-105 transition"><span class="absolute bottom-1 right-1 bg-black/80 text-[9px] text-white px-1 rounded font-bold">🔍 Büyüt</span></div>`).join('')}}
                </div>
            </div>` : ''}}

            <div class="space-y-4 mb-6 text-xs sm:text-sm text-slate-700 leading-relaxed font-medium">
                <div class="p-4 bg-sky-50 rounded-2xl border border-sky-200">
                    <h4 class="font-black text-sky-950 text-sm mb-1">🏗️ Pano Karkası & Mekanik Mimari</h4>
                    <p>${{p.specs}}</p>
                </div>
                <div class="p-4 bg-slate-50 rounded-2xl border border-slate-200">
                    <h4 class="font-black text-slate-900 text-sm mb-1">🔌 Pano İçi Kablaj, Klemens & İletken Düzeni</h4>
                    <p>${{p.interior}}</p>
                </div>
            </div>

            <div class="mb-6">
                <h4 class="text-xs font-black uppercase text-slate-400 tracking-wider mb-2">Entegre Edilen Ana Ekipman & Donanımlar:</h4>
                <div class="flex flex-wrap gap-2">
                    ${{compTags}}
                </div>
            </div>

            <div class="pt-4 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-4">
                <a href="${{waLink}}" target="_blank" class="w-full sm:w-auto bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm py-3 px-6 rounded-2xl transition flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/20">
                    <span>💬 Benzer Pano / Proje İçin Teklif Al</span>
                </a>
                <a href="${{SITE_URL}}/projeler/" class="text-xs font-bold text-sky-600 hover:text-sky-700">
                    Tüm Projeleri İncele ➔
                </a>
            </div>
        `;
        document.getElementById('marquee-modal').classList.remove('hidden');
    }}

    function closeMarqueeModal() {{
        document.getElementById('marquee-modal').classList.add('hidden');
    }}

    function openBrandModal(brandId) {{
        const b = BRAND_DATA.find(x => x.id === brandId);
        if (!b) return;

        const srvHtml = (b.services || []).map(s => `<li class="flex items-center gap-2 text-xs font-semibold text-slate-700"><span class="text-sky-500 font-bold">✔</span> ${{s}}</li>`).join('');
        const waText = encodeURIComponent(`Merhaba GKM Elektrik, tesisimizdeki ${{b.name}} sistemleri ve pano tedariği için görüşmek istiyoruz.`);
        const waLink = `https://wa.me/${{WHATSAPP_PHONE}}?text=${{waText}}`;

        document.getElementById('brand-modal-content').innerHTML = `
            <div class="flex items-center justify-between pb-4 border-b border-slate-100 mb-6">
                <div class="flex items-center gap-4">
                    <div class="h-14 w-32 bg-slate-50 border border-slate-200 rounded-2xl flex items-center justify-center p-2">
                        <img src="${{SITE_URL}}/assets/brands/${{b.file}}" alt="${{b.name}} Logo" class="max-h-8 max-w-full object-contain">
                    </div>
                    <div>
                        <h3 class="text-xl font-black text-slate-900">${{b.name}}</h3>
                        <p class="text-xs text-sky-600 font-bold">${{b.tagline}}</p>
                    </div>
                </div>
            </div>

            <div class="space-y-4 mb-6">
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed font-medium">
                    ${{b.desc}}
                </p>
                <div class="bg-slate-50 p-4 rounded-2xl border border-slate-200">
                    <h4 class="text-xs font-black uppercase text-slate-400 tracking-wider mb-3">GKM Elektrik ${{b.name}} Mühendislik Yetkinlikleri:</h4>
                    <ul class="space-y-2">
                        ${{srvHtml}}
                    </ul>
                </div>
                ${{b.guide_slug ? `
                <div class="p-3 bg-sky-50 rounded-xl border border-sky-200 flex items-center justify-between">
                    <div>
                        <span class="text-[10px] font-black uppercase text-sky-600">İlgili Teknik Rehber</span>
                        <div class="text-xs font-bold text-slate-900">${{b.guide_title}}</div>
                    </div>
                    <a href="${{SITE_URL}}/rehber/${{b.guide_slug}}/" class="bg-sky-600 hover:bg-sky-700 text-white text-[11px] font-bold py-1.5 px-3 rounded-lg shadow transition whitespace-nowrap">
                        Rehberi Oku ➔
                    </a>
                </div>` : ''}}
            </div>

            <div class="pt-4 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-3">
                <a href="${{waLink}}" target="_blank" class="w-full sm:w-auto bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs py-3 px-5 rounded-xl transition flex items-center justify-center gap-2 shadow-lg shadow-emerald-500/20">
                    <span>💬 ${{b.name}} Çözümleri İçin Teklif Al</span>
                </a>
                <a href="https://gkmelektrik.com" target="_blank" class="text-xs font-bold text-slate-600 hover:text-sky-600 flex items-center gap-1">
                    <span>🛒 gkmelektrik.com Mağazası</span> ➔
                </a>
            </div>
        `;
        document.getElementById('brand-modal').classList.remove('hidden');
    }}

    function closeBrandModal() {{
        document.getElementById('brand-modal').classList.add('hidden');
    }}

    // Close modals on Escape key
    document.addEventListener('keydown', function(e) {{
        if (e.key === 'Escape') {{
            closeLightbox();
            closeMarqueeModal();
            closeBrandModal();
        }}
    }});
    </script>
</body>
</html>
    """


CATEGORY_PILLAR_TARGETS = {
    "elektrik-panosu-salt": [
        ("/elektrik-panosu-salt/", "Elektrik Panosu İmalatı & Şalt Çözümleri (Ana Kategori)"),
        ("/rehber/iec-61439-form-4b-cekmeceli-mcc-panosu-tasarim-standartlari/", "Çekmeceli MCC Pano (IEC 61439 Form 4b) Tasarım Standartları"),
        ("/rehber/iec-61439-tip-testli-ana-dagitim-panosu-adp-kriterleri/", "Tip Testli Ana Dağıtım Panosu (ADP) Kriterleri"),
        ("/rehber/harmonik-filtreli-kompanzasyon-panosu-hesabi-ve-imalati/", "Harmonik Filtreli Kompanzasyon Panosu Hesabı ve İmalatı"),
        ("/rehber/kompanzasyon-panosu-fiyatlari-harmonik-filtreli-reaktif-guc/", "Kompanzasyon Panosu & Reaktif Güç Çözümleri"),
    ],
    "plc-scada-yazilim": [
        ("/plc-scada-yazilim/", "PLC & SCADA Yazılım Otomasyonu (Ana Kategori)"),
        ("/rehber/soguk-oda-otomasyonu-plc-scada-uzaktan-izleme-panosu/", "Soğuk Oda Otomasyonu (PLC & SCADA Uzaktan İzleme)"),
        ("/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/", "Soğuk Hava Deposu Merkezi PLC & SCADA Otomasyonu"),
        ("/rehber/siemens-s7-1200-ve-s7-1500-scl-programlama-standartlari/", "Siemens S7-1200 / S7-1500 SCL & SCADA Programlama"),
        ("/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/", "SCADA Sistemleri & Endüstriyel Enerji İzleme"),
        ("/rehber/gkm-ets-enerji-izleme-kompanzasyon-ve-reaktif-ceza-takip-yazilimi/", "GKM ETS Enerji İzleme & Reaktif Ceza Takip Yazılımı"),
        ("/rehber/plc-otomasyon-sistemleri-siemens-delta-schneider-programlama/", "PLC Otomasyon Sistemleri (Siemens, Delta, Schneider)"),
    ],
    "makine-otomasyonu": [
        ("/makine-otomasyonu/", "Makine Otomasyonu & Servo Sistemleri (Ana Kategori)"),
        ("/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/", "Elektrikçi Sakarya & Makine Bakımcı (Adapazarı, Geyve, Kocaeli)"),
        ("/rehber/boyahane-otomasyonu-ve-boyahane-takip-programi-mes-scada/", "Boyahane Otomasyonu & Boyahane Takip Programı (MES v2.5)"),
        ("/rehber/kantar-ve-tartim-otomasyonu-terazi-barkod-yazici-entegrasyonu/", "Endüstriyel Kantar, Tartım & Barkod Etiket Otomasyonu"),
        ("/rehber/tekstil-boyahane-uretim-takip-yazilimi-refakat-karti-recete-sistemi/", "Tekstil Boyahane Üretim & Refakat Kartı Takip Yazılımı"),
        ("/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/", "Özel Makine Otomasyonu, Servo & HMI Yazılım Çözümleri"),
        ("/rehber/beckhoff-twincat-3-ile-ethercat-cok-eksenli-hareket-kontrolu/", "Beckhoff TwinCAT 3 & EtherCAT Çok Eksenli Hareket Kontrolü"),
        ("/rehber/iso-13849-1-makine-emniyet-devresi-tasarimi-sil-pl-hesabi/", "ISO 13849-1 Makine Emniyet Devresi & PLr / SIL Hesabı"),
        ("/rehber/endustriyel-otomasyon-fabrika-hat-modernizasyonu-anahtar-teslim/", "Endüstriyel Otomasyon & Fabrika Hat Modernizasyonu"),
    ],
    "pcb-elektronik-tasarim": [
        ("/pcb-elektronik-tasarim/", "Endüstriyel PCB & Elektronik Tasarım (Ana Kategori)"),
        ("/rehber/adaptor-ve-guc-kaynagi-otomatik-test-cihazi-yazilimi/", "Adaptör & Güç Kaynağı Otomatik Test Sistemi ve Yazılımı"),
        ("/rehber/endustriyel-ortamlar-icin-4-katmanli-pcb-tasarim-kurallari/", "Endüstriyel Ortamlar İçin 4-Katmanlı EMC Korumalı PCB Tasarımı"),
        ("/rehber/altium-designer-ile-yuksek-akim-ve-sicaklik-yonetimi-pcb/", "Altium Designer Yüksek Akım & Termal PCB Tasarımı"),
        ("/hesaplama/", "Mühendislik Hesaplama Araçları (Kablo Kesiti, Gerilim Düşümü, Kompanzasyon)"),
    ],
}


def get_contextual_pillar_links(cat_key, current_slug=""):
    """Build contextual in-article links pointing up to the category hub and top GSC pillars."""
    targets = CATEGORY_PILLAR_TARGETS.get(cat_key, [])
    items = []
    for path, label in targets:
        if current_slug and current_slug in path:
            continue
        items.append(f'<li><a href="{SITE_URL}{path}" class="text-sky-700 hover:text-sky-900 underline decoration-sky-300 underline-offset-4 font-bold">{label}</a></li>')
    items.append(f'<li><a href="{SITE_URL}/projeler/" class="text-sky-700 hover:text-sky-900 underline decoration-sky-300 underline-offset-4 font-bold">Gerçek Saha Projeleri &amp; Devreye Alma Referansları</a></li>')
    items.append(f'<li><a href="{SITE_URL}/hesaplama/" class="text-sky-700 hover:text-sky-900 underline decoration-sky-300 underline-offset-4 font-bold">Online Elektrik &amp; Otomasyon Hesaplayıcıları</a></li>')
    return f"""
            <aside class="mt-10 p-6 rounded-2xl bg-sky-50/80 border border-sky-200">
                <div class="text-xs font-black uppercase tracking-wider text-sky-800 mb-2">Bu Alandaki Temel Mühendislik Rehberleri &amp; Çözüm Sayfaları</div>
                <p class="text-[11px] font-bold text-slate-600 mb-3">📍 Yerinde Keşif, Pano İmalatı &amp; 7/24 Saha Servis Bölgemiz: Sakarya • Düzce • Bolu • Kocaeli (Gebze / İzmit) • İstanbul • Bilecik</p>
                <ul class="space-y-2 text-sm">
                    {''.join(items)}
                </ul>
            </aside>"""


def render_zoom_gallery(badge_title, count_label, screens, bg_cls="bg-slate-900"):
    """Render an uncropped, clickable fullscreen-zoom screenshot gallery."""
    cards = "".join([f"""
                <figure class="rounded-2xl overflow-hidden border border-slate-200 shadow-sm bg-white hover:border-sky-400 transition group cursor-zoom-in" onclick="openLightbox('{SITE_URL}/assets/{fn}', '{ttl} — {desc}')">
                    <div class="relative overflow-hidden {bg_cls}">
                        <img src="{SITE_URL}/assets/{fn}" alt="{ttl}" class="w-full h-64 object-contain {bg_cls} group-hover:scale-[1.02] transition duration-300" loading="eager">
                        <span class="absolute top-2.5 right-2.5 bg-slate-950/80 text-white text-[10px] font-bold px-2.5 py-1 rounded-full">🔍 Büyüt</span>
                    </div>
                    <figcaption class="p-4">
                        <div class="text-sm font-black text-slate-900 mb-1">{ttl}</div>
                        <p class="text-xs text-slate-600 leading-relaxed font-medium">{desc}</p>
                    </figcaption>
                </figure>""" for fn, ttl, desc in screens])
    return f"""
            <div class="mb-10">
                <div class="flex items-center justify-between mb-4">
                    <span class="text-xs font-black uppercase tracking-wider text-sky-700">{badge_title}</span>
                    <span class="text-[11px] font-bold text-slate-500">{count_label}</span>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">{cards}
                </div>
            </div>"""


def build_article_page(article, all_discussions):
    header = get_base_header(active_nav=article["category"])
    footer = get_base_footer()
    svg_diagram = generate_svg_diagram(article.get("diagram_type", "default"), article["title"])

    # WhatsApp pre-filled link
    wa_msg = f"Merhaba GKM Elektrik, '{article['title']}' konulu rehberinizi okudum. Benzer bir projemiz var, teknik detayları danışmak ve teklif almak istiyorum."
    wa_link = f"https://wa.me/{WHATSAPP_PHONE}?text={urllib_quote(wa_msg)}"

    cat_info = CATEGORIES.get(article["category"], {})
    cat_img = cat_info.get("img", "assets/gkm_0_g_kmen_elektrik__amp__otomasyo.webp")
    is_cold_storage = ("soguk" in article["slug"] or "ots" in article["slug"])
    is_plc_sakarya = ("plc-otomasyon-sakarya" in article["slug"])
    is_machine_sakarya = ("makine-otomasyonu-sakarya" in article["slug"])
    if is_cold_storage:
        article_og_img = "assets/sakarya-adapazari-soguk-hava-deposu-otomasyonu.webp"
        cold_screens = [
            ("sakarya-adapazari-soguk-hava-deposu-otomasyonu.webp", "1. Soğuk Hava Deposu Merkezi PLC & SCADA Sistemi", "Kompresör kaskad kontrolü, akıllı defrost, oda sıcaklık/nem takibi ve telefon/e-posta/WhatsApp alarm altyapısı."),
            ("sakarya-soguk-oda-plc-scada-otomasyon-panosu.webp", "2. Özşekerci Gıda 8 Odalı Soğuk Hava SCADA & Saha Panosu", "Sahada devreye alınan 8 odalı soğuk hava deposu dokunmatik HMI operatör paneli ve uzaktan izleme sistemi.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK SOĞUK HAVA &amp; SOĞUK ODA OTOMASYON EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "2 Saha Görseli", cold_screens, "bg-slate-900")
    elif is_plc_sakarya:
        article_og_img = "assets/sakarya-plc-otomasyon-boy-kesim-hmi.webp"
        plc_screens = [
            ("sakarya-plc-otomasyon-boy-kesim-hmi.webp", "1. Sakarya PLC Otomasyon — Otomatik Boy Kesim HMI", "Yüksek hızlı otomatik boy kesim makinesi operatör HMI ekranı, reçete ve metraj ayar paneli."),
            ("adapazari-plc-enkoder-kalibrasyon-hmi.webp", "2. Adapazarı PLC Yüksek Hızlı Enkoder Kalibrasyon Ekranı", "Kesim motoru ve enkoder senkronizasyonu için sahada devreye alınan hassas kalibrasyon arayüzü.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK PLC &amp; HMI OTOMASYON EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "2 Saha Görseli", plc_screens, "bg-slate-900")
    elif is_machine_sakarya:
        article_og_img = "assets/sakarya-makine-otomasyonu-kumas-sarim.webp"
        mac_screens = [
            ("sakarya-makine-otomasyonu-kumas-sarim.webp", "1. Kumaş Sarım & Metraj Kontrol Makinesi", "Sakarya ve Adapazarı bölgesinde PLC/HMI ve hız kontrollü olarak devreye alınan kumaş sarım hattı."),
            ("sakarya-plc-terazi-barkod-entegrasyon.webp", "2. Endüstriyel Terazi & Termal Barkod Yazıcı Entegrasyonu", "Teraziden canlı kilo okuyup doğrudan termal barkod etiketi basan PLC entegrasyon sistemi.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK MAKİNE OTOMASYON SAHA FOTOĞRAFLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "2 Saha Görseli", mac_screens, "bg-slate-900")
    elif "elektrikci-makine-bakimci" in article["slug"]:
        article_og_img = "assets/sakarya-elektrikci-makine-bakimci-ariza-tamiri.webp"
        bakim_screens = [
            ("sakarya-elektrikci-makine-bakimci-ariza-tamiri.webp", "1. Sakarya, Adapazarı, Geyve & Kocaeli Acil Elektrikçi & Makine Bakımcı", "Çoklu servo sürücü, PLC ve fabrika otomasyon panolarında yerinde arıza tespiti, kablaj düzenleme ve devreye alma."),
            ("sakarya-plc-otomasyon-boy-kesim-hmi.webp", "2. Saha Makine Revizyonu & PLC/HMI Arıza Çözümü", "Duran üretim makinelerinde PLC, sürücü, enkoder ve operatör paneli arızalarına aynı gün müdahale.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK SAHA ELEKTRİKÇİ &amp; MAKİNE BAKIM MÜDAHALELERİ (BÜYÜTMEK İÇİN TIKLAYIN)", "2 Saha Görseli", bakim_screens) + """
            <div class="mb-10 rounded-2xl overflow-hidden border border-slate-200 bg-slate-50 p-5">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-3">
                    <div>
                        <span class="text-xs font-black text-sky-700 uppercase">📍 HARİTA KONUMUMUZ (GEYVE • ADAPAZARI • SAKARYA • KOCAELİ)</span>
                        <div class="text-sm font-bold text-slate-800 mt-0.5">Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya</div>
                    </div>
                    <a href="https://www.google.com/maps/search/?api=1&query=Gazi+S%C3%BCleyman+Pa%C5%9Fa+Mah.+Hac%C4%B1+Mecit+Efendi+Sk.+No+8+Geyve+Sakarya" target="_blank" rel="noopener" class="bg-sky-600 hover:bg-sky-500 text-white font-black text-xs px-4 py-2.5 rounded-xl text-center">📍 Haritada Aç</a>
                </div>
                <div class="rounded-xl overflow-hidden border border-slate-200 h-60">
                    <iframe title="GKM Elektrik Harita Konumu" src="https://maps.google.com/maps?q=Gazi%20S%C3%BCleyman%20Pa%C5%9Fa%20Mah.%20Hac%C4%B1%20Mecit%20Efendi%20Sk.%20No%208%20Geyve%20Sakarya&t=&z=14&ie=UTF8&iwloc=&output=embed" class="w-full h-full border-0" loading="lazy"></iframe>
                </div>
            </div>"""
    elif "tekstil-boyahane" in article["slug"] or "boyahane-otomasyonu" in article["slug"]:
        article_og_img = "assets/boyahane-takip-programi-canli-mal-surec-izleme.webp"
        boya_screens = [
            ("boyahane-takip-programi-canli-mal-surec-izleme.webp", "1. Canlı Mal & Süreç Takip Portalı (SCADA/PLC Aktif)", "Depodaki ham kumaştan (5.250 kg) HT Boyama, Ram Fırını ve Rolik Sarıma kadar 6 adımlı gerçek zamanlı parti ve stok izleme."),
            ("boyahane-ram-firini-8-kamara-otomasyon-izleme.webp", "2. 8 Kamaralı Ram Fırın Parkuru İzleme (HMI)", "Effe Pasha 8 & 6 kamara kurutma tünelinde K-1..K-8 sıcaklıkları (141°C-168°C), Fular-Ram/Termosol hesaplayıcı ve barkodla fırına alma."),
            ("tekstil-rolik-sarim-barkod-kontrol-masasi.webp", "3. Demaş & Ege Rolik Sarım Kontrol Masaları", "Demaş D-100, Elit-200 ve Ege masalarında barkod okutup sarıma başlama, metraj/kg kaydı ve tek tıkla müşteri çeki listesi yazdırma."),
            ("tekstil-ham-kumas-depo-stok-takip-programi.webp", "4. Müşteri Ham Kumaş Deposu & MES v2.5 Kontrolü", "5 barkod cihazı ve cep telefonu (192.168.x.x) erişimiyle ham kumaş girişi, irsaliye eşleştirme ve parti açma paneli."),
            ("tekstil-boyahane-refakat-karti-takip-sistemi.webp", "5. Dijital A4 Boyahane Refakat Kartı & Barkod", "Fular-Ram sıkma/emdirme, Pad-Termosol fikse parametreleri, kimyasal dozaj ve barkodlu A4 refakat kartı yazdırma."),
            ("tekstil-boyahane-boya-recetesi-otomasyonu.webp", "6. Otomatik Boya Reçetesi & Kimyasal Tartım", "1:8 flotte oranı (4000 L su), Glauber tuzu, soda ve reaktif boyar madde miktarlarını otomatik hesaplayan laboratuvar ekranı."),
            ("boyahane-coklu-parti-kazan-kuyruk-takibi.webp", "7. Çoklu Müşteri & İstasyon Kuyruk Takibi", "Mavi Giyim, Koton ve Zorlu Tekstil partilerinin HT Kazan ve Rolik Sarım istasyonlarındaki canlı kuyruk durumu."),
            ("tekstil-boyahane-fason-efatura-cari-takip.webp", "8. Boyahane E-Fatura (5/10 Tevkifat) & Cari Bakiye", "Sevkiyattan düşen irsaliyeleri %20 KDV + 5/10 fason tekstil tevkifatlı Resmi E-Fatura ve cari ekstreye dönüştürme ekranı.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK FABRİKA &amp; BOYAHANE SİSTEM EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "8 Canlı Modül", boya_screens, "bg-slate-100")
    elif "kantar-ve-tartim-otomasyonu" in article["slug"]:
        article_og_img = "assets/tir-kantari-ve-kantar-otomasyon-programi.webp"
        kantar_screens = [
            ("tir-kantari-ve-kantar-otomasyon-programi.webp", "1. Tır Kantarı & Endüstriyel Kantar Otomasyon Programı (1. & 2. Tartım)", "Araç plakası, firma, ürün, irsaliye ve dara kontrolü ile 1. Tartım (Giriş) / 2. Tartım (Çıkış), otomatik kantar fişi basımı ve bekleyen araç takibi."),
            ("kantar-indikator-pc-ve-epson-fis-yazici-kurulumu.webp", "2. Saha Kantar Kabini: İndikatör, PC Yazılım & Epson Fiş Yazıcı", "Endüstriyel kantar göstergesi (RS-232), otomasyon bilgisayarı ve Epson LX-350 nokta vuruşlu tartım fişi yazıcısının gerçek saha kurulumu."),
            ("tir-kantari-otomatik-tartim-fisi-cikti.webp", "3. Otomatik Basılan Tır Kantarı Tartım Fişi (Brüt / Dara / Net)", "2. tartım tamamlandığı anda yazıcıdan otomatik çıkan; fiş no, plaka, şoför, giriş-çıkış saati ve brüt-dara-net ağırlıkları içeren gerçek fiş çıktısı."),
            ("terazi-okuma-barkod-etiket-otomasyon-programi.webp", "4. Terazi Okuma & Otomatik Termal Barkod Etiket Programı", "Kantar veya baskül sabitlendiğinde (stabil) otomatik kilo kaydı alıp Argox/Zebra yazıcıdan barkodlu ürün ve stok etiketi basan yazılım.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK KANTAR &amp; BARKOD OTOMASYON EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "4 Canlı Görsel", kantar_screens)
    elif "adaptor-ve-guc-kaynagi" in article["slug"]:
        article_og_img = "assets/adaptor-test-cihazi-otomasyon-yazilimi-pass.webp"
        adaptor_screens = [
            ("adaptor-test-cihazi-otomasyon-yazilimi-pass.webp", "1. Otomatik Yük Testi — PASS (GEÇTİ) Ekranı", "9W yük altında taş dirençten geçen akım (1.46A) ve bara gerilimi (10.32V) INA219 sensörüyle canlı okunup seri port günlüğüne işlenir."),
            ("adaptor-test-sistemi-24v-asiri-voltaj-koruma.webp", "2. 24V Aşırı Voltaj Tespiti & MOSFET Koruma", "Test hattına yanlışlıkla 24V adaptör takıldığında devre 17.18V üzerinde korumaya geçer, MOSFET yükü açılmaz (0.00A) ve kartlar yanmaz.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK ADAPTÖR TEST SİSTEMİ EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "2 Canlı Ekran", adaptor_screens)
    elif "gkm-ets-enerji-izleme" in article["slug"]:
        article_og_img = "assets/gkm-ets-enerji-izleme-ozet-paneli.webp"
        ets_screens = [
            ("gkm-ets-reaktif-ceza-enduktif-kapasitif-takip.webp", "1. Endüktif (%20) & Kapasitif (%15) Reaktif Ceza İbreleri", "Aylık ve günlük endüktif/kapasitif oranlar canlı kadranlarla izlenir; limitlere yaklaşıldığında pf_low kritik alarmı üretilir."),
            ("gkm-ets-enerji-izleme-ozet-paneli.webp", "2. GKM ETS Canlı Özet Paneli (kWh, Max Demand & PF Riski)", "Toplam enerji tüketimi, Max Demand (kW), Güç Faktörü (PF) riski, maliyet (TRY) ve en çok tüketen bölümler tek ekranda sıralanır."),
            ("gkm-ets-kompanzasyon-pf-trend-izleme.webp", "3. Kompanzasyon PF Trend Grafiği & Tahmini Ceza Analizi", "Güç faktörü (0.980 hedefi) saatlik trend grafiğiyle izlenir; son 1 saat / 24 saat reaktif riski ve tahmini günlük ceza bedeli hesaplanır.")
        ]
        field_gallery_html = render_zoom_gallery("📸 GERÇEK GKM ETS ENERJİ &amp; REAKTİF CEZA EKRANLARI (İNCELEMEK İÇİN RESME TIKLAYIN)", "3 Canlı Ekran", ets_screens)
    else:
        topic_img = get_topic_image(article)
        article_og_img = topic_img
        field_gallery_html = f"""
            <div class="mb-8 rounded-2xl overflow-hidden border border-slate-200 shadow-sm bg-white hover:border-sky-400 transition group cursor-zoom-in" onclick="openLightbox('{SITE_URL}/{topic_img}', '{article['title']}')">
                <div class="relative bg-slate-900">
                    <img src="{SITE_URL}/{topic_img}" alt="Sakarya Adapazarı {article['title']} - GKM Elektrik Otomasyon" class="w-full max-h-96 object-contain bg-slate-900 mx-auto group-hover:scale-[1.01] transition duration-300" loading="eager">
                    <span class="absolute top-3 right-3 bg-slate-950/80 text-white text-[11px] font-bold px-3 py-1 rounded-full">🔍 Tam Ekran İncele</span>
                </div>
                <div class="p-3.5 text-xs font-bold text-slate-700 bg-slate-50 border-t border-slate-200">📸 {article['title']} — Görseli büyütmek için üzerine tıklayın</div>
            </div>"""

    # Discussions for this article
    article_discussions = all_discussions.get(article["slug"], [])
    qa_cards_html = ""
    schema_faq_items = []

    for item in article_discussions:
        replies_html = ""
        for rep in item.get("replies", []):
            replies_html += f"""
            <div class="mt-3.5 p-4 rounded-2xl {'bg-sky-50/90 border border-sky-200' if rep.get('verified') else 'bg-slate-100 border border-slate-200'} text-xs leading-relaxed">
                <div class="flex items-center justify-between mb-1.5">
                    <span class="font-black text-slate-900 flex items-center gap-1.5">
                        {'<span class="bg-sky-600 text-white text-[10px] font-bold px-2 py-0.5 rounded-md">GKM Ekibi</span> ' + rep['author'] if rep.get('verified') else '👤 ' + rep['author']}
                    </span>
                    <span class="text-[10px] text-slate-400 font-semibold">{rep['date']}</span>
                </div>
                <p class="text-slate-700 font-medium">{rep['text']}</p>
            </div>
            """

            # Add to Schema FAQ
            if rep.get("verified"):
                schema_faq_items.append({
                    "@type": "Question",
                    "name": item["question"],
                    "acceptedAnswer": {
                        "@type": "Answer",
                        "text": rep["text"]
                    }
                })

        qa_cards_html += f"""
        <div class="bg-slate-50 rounded-2xl border border-slate-200 p-5 sm:p-6 transition hover:border-sky-300">
            <div class="flex items-center justify-between gap-2 mb-2">
                <div class="flex items-center gap-2">
                    <span class="w-8 h-8 rounded-full bg-slate-200 text-slate-700 flex items-center justify-center font-black text-xs">
                        {item['author_name'][:1]}
                    </span>
                    <div>
                        <span class="font-black text-slate-900 text-xs sm:text-sm block">{item['author_name']}</span>
                        <span class="text-[11px] text-slate-400 font-semibold">{item.get('company', 'Mühendis')}</span>
                    </div>
                </div>
                <span class="text-[11px] font-bold text-slate-400">📅 {item.get('date', 'Güncel')}</span>
            </div>

            <p class="text-slate-800 text-xs sm:text-sm font-semibold mt-2 mb-3 bg-white p-3.5 rounded-xl border border-slate-200">
                ❓ {item['question']}
            </p>

            <div class="pl-2 sm:pl-4 border-l-2 border-sky-300 space-y-2">
                {replies_html}
            </div>
        </div>
        """

    # Schema FAQ JSON fragment
    faq_schema_str = ""
    if schema_faq_items:
        faq_schema_json = {
            "@type": "FAQPage",
            "mainEntity": schema_faq_items
        }
        faq_schema_str = ",\n" + json.dumps(faq_schema_json, ensure_ascii=False, indent=8)

    return f"""<!DOCTYPE html>
<html lang="tr" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{article['title']} | GKM Elektrik &amp; Mühendislik</title>
    <meta name="description" content="{article['summary']}">
    <meta name="keywords" content="{article['title']}, {article.get('category_title', 'Otomasyon')}, sakarya otomasyon, adapazarı otomasyon, düzce otomasyon, bolu otomasyon, kocaeli otomasyon, istanbul otomasyon, soğuk hava otomasyonu, plc scada, gkm elektrik">
    <link rel="icon" href="{SITE_URL}/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="192x192" href="{SITE_URL}/assets/favicon-192.png">
    <link rel="apple-touch-icon" href="{SITE_URL}/assets/apple-touch-icon.png">
    <link rel="canonical" href="{SITE_URL}/rehber/{article['slug']}/">

    <!-- Security Headers -->
    <meta http-equiv="X-Content-Type-Options" content="nosniff">
    <meta name="referrer" content="strict-origin-when-cross-origin">

    <!-- Open Graph -->
    <meta property="og:title" content="{article['title']}">
    <meta property="og:description" content="{article['summary']}">
    <meta property="og:url" content="{SITE_URL}/rehber/{article['slug']}/">
    <meta property="og:image" content="{SITE_URL}/{article_og_img}">
    <meta property="og:type" content="article">

    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
        body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    </style>

    <!-- Schema.org Article, Breadcrumbs & Q&A FAQ -->
    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "BreadcrumbList",
          "itemListElement": [
            {{
              "@type": "ListItem",
              "position": 1,
              "name": "Ana Sayfa",
              "item": "{SITE_URL}/"
            }},
            {{
              "@type": "ListItem",
              "position": 2,
              "name": "{article.get('category_title', 'Mühendislik')}",
              "item": "{SITE_URL}/{article['category']}/"
            }},
            {{
              "@type": "ListItem",
              "position": 3,
              "name": "{article['title']}",
              "item": "{SITE_URL}/rehber/{article['slug']}/"
            }}
          ]
        }},
        {{
          "@type": "TechArticle",
          "headline": "{article['title']}",
          "description": "{article['summary']}",
          "author": {{
            "@type": "Organization",
            "name": "GKM Elektrik & Mühendislik",
            "url": "{MAIN_WEBSITE}"
          }},
          "publisher": {{
            "@type": "Organization",
            "name": "GKM Elektrik",
            "url": "{MAIN_WEBSITE}"
          }},
          "datePublished": "{article.get('date', '2026-11-12')}",
          "inLanguage": "tr"
        }}{faq_schema_str}
      ]
    }}
    </script>
</head>
<body class="bg-slate-100 text-slate-800 font-sans antialiased selection:bg-sky-500 selection:text-white min-h-screen flex flex-col justify-between">

    {header}

    <!-- Article Header Banner -->
    <section class="py-12 border-b border-sky-950 bg-gradient-to-br from-[#001c30] to-[#00111f] text-white">
        <div class="max-w-4xl mx-auto px-4 sm:px-6">
            
            <nav class="flex items-center gap-2 text-xs font-semibold text-slate-400 mb-4">
                <a href="{SITE_URL}/" class="hover:text-sky-400">Ana Sayfa</a>
                <span>/</span>
                <a href="{SITE_URL}/{article['category']}/" class="text-sky-400 hover:underline">{article.get('category_title', 'Kategori')}</a>
                <span>/</span>
                <span class="text-slate-500 truncate max-w-xs">{article['slug']}</span>
            </nav>

            <div class="flex items-center gap-3 text-xs font-bold text-slate-300 mb-4">
                <span class="bg-sky-500 text-slate-950 px-3 py-1 rounded-full uppercase">{article.get('category_title', 'Mühendislik')}</span>
                <span>⏱️ {article.get('reading_time', '7 dk')}</span>
                <span>📅 {article.get('date', 'Güncel')}</span>
            </div>

            <h1 class="text-2xl sm:text-4xl font-black text-white leading-tight mb-4">
                {article['title']}
            </h1>

            <p class="text-slate-300 text-sm sm:text-base leading-relaxed font-medium">
                {article['summary']}
            </p>

            <div class="mt-6 pt-6 border-t border-slate-800 flex flex-wrap items-center justify-between gap-4 text-xs text-slate-300">
                <div class="flex flex-wrap items-center gap-2.5">
                    <a href="tel:+90{WHATSAPP_PHONE[2:]}" class="bg-sky-500 hover:bg-sky-400 text-slate-950 font-black px-4 py-2.5 rounded-xl transition">📞 {PHONE_DISPLAY} — Hemen Ara</a>
                    <a href="{wa_link}" target="_blank" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black px-4 py-2.5 rounded-xl transition">💬 WhatsApp'tan Fotoğraf / Teklif Gönder</a>
                </div>
                <span class="text-sky-400 font-bold">Sakarya • Adapazarı • Kocaeli • Tüm Türkiye</span>
            </div>

        </div>
    </section>

    <!-- Article Content Body -->
    <main class="max-w-4xl mx-auto px-4 sm:px-6 py-12 flex-1 w-full">
        <div class="bg-white rounded-3xl p-6 sm:p-12 border border-slate-200 shadow-sm">
            
            <!-- Real Field Photography -->
            {field_gallery_html}

            <!-- Technical SVG Schematic -->
            <div class="mb-10 rounded-2xl overflow-hidden border border-slate-200 shadow-sm">
                {svg_diagram}
            </div>

            <!-- Body HTML -->
            <div class="prose max-w-none">
                {article['html_body']}
            </div>
            {get_contextual_pillar_links(article['category'], article['slug'])}

            <!-- Article Call To Action Box -->
            <div class="mt-14 p-8 rounded-2xl bg-gradient-to-r from-[#001c30] to-[#00111f] text-white border border-sky-900 shadow-xl">
                <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-6">
                    <div>
                        <span class="text-[10px] font-black uppercase tracking-widest text-sky-400 block mb-1">PROJENİZ İÇİN TEKNİK DESTEK</span>
                        <h3 class="text-xl sm:text-2xl font-black mb-2">{article.get('cta_headline', 'Bu Alanda Projeniz mi Var?')}</h3>
                        <p class="text-slate-300 text-xs sm:text-sm font-medium leading-relaxed max-w-xl">
                            {article.get('cta_text', 'Mühendislerimizle görüşerek teknik detayları netleştirebilir, malzeme listesi ve anahtar teslim uygulama teklifi alabilirsiniz.')}
                        </p>
                    </div>
                    <div class="flex flex-col sm:flex-row gap-3 w-full sm:w-auto">
                        <a href="{wa_link}" target="_blank" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm py-3 px-5 rounded-xl shadow-lg transition text-center flex items-center justify-center gap-2">
                            <span>💬 WhatsApp ile Proje Danış</span>
                        </a>
                        <a href="tel:{WHATSAPP_PHONE}" class="bg-white/10 hover:bg-white/20 text-white font-bold text-xs py-3 px-5 rounded-xl border border-white/20 transition text-center">
                            📞 {PHONE_DISPLAY}
                        </a>
                    </div>
                </div>
            </div>

            <!-- Topic Cluster Internal SEO Hub Links -->
            <div class="mt-10 p-6 rounded-2xl bg-slate-50 border border-slate-200">
                <div class="text-[11px] font-black uppercase tracking-widest text-sky-700 mb-3">GKM Elektrik &amp; Otomasyon — Sakarya &amp; Marmara Çözüm Merkezleri</div>
                <div class="flex flex-wrap gap-2.5 text-xs font-bold">
                    <a href="{SITE_URL}/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Sakarya Otomasyon &amp; Elektrik Mühendislik</a>
                    <a href="{SITE_URL}/makine-otomasyonu/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Sakarya Makine Otomasyonu</a>
                    <a href="{SITE_URL}/plc-scada-yazilim/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Sakarya PLC &amp; SCADA Programlama</a>
                    <a href="{SITE_URL}/elektrik-panosu-salt/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Sakarya Elektrik Pano İmalatı</a>
                    <a href="{SITE_URL}/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Sakarya Soğuk Hava Otomasyonu</a>
                    <a href="{SITE_URL}/rehber/soguk-oda-otomasyonu-plc-scada-uzaktan-izleme-panosu/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Soğuk Oda Otomasyonu</a>
                    <a href="{SITE_URL}/rehber/plc-otomasyon-sakarya-adapazari-endustriyel-scada/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">PLC Otomasyon Sakarya</a>
                    <a href="{SITE_URL}/rehber/adapazari-otomasyon-sakarya-endustriyel-plc-scada-firmalari/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Adapazarı Otomasyon Firmaları</a>
                    <a href="{SITE_URL}/rehber/elektrikci-makine-bakimci-sakarya-adapazari-geyve-kocaeli/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Elektrikçi Sakarya &amp; Makine Bakımcı (Geyve / Adapazarı / Kocaeli)</a>
                    <a href="{SITE_URL}/rehber/elektrik-panosu-imalati-sakarya-adp-mcc-kumanda-panosu/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Elektrik Panosu İmalatı Sakarya</a>
                    <a href="{SITE_URL}/rehber/kompanzasyon-panosu-bakimi-sakarya-reaktif-ceza-onleme/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Kompanzasyon Panosu &amp; Bakımı Sakarya</a>
                    <a href="{SITE_URL}/rehber/kocaeli-gebze-otomasyon-inverter-surucu-plc-ariza-tamiri/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Kocaeli &amp; Gebze Otomasyon / Sürücü Tamiri</a>
                    <a href="{SITE_URL}/rehber/scada-sistemleri-turkiye-geneli-endustriyel-iot-izleme/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">SCADA Sistemleri &amp; Endüstriyel IoT</a>
                    <a href="{SITE_URL}/rehber/plc-otomasyon-sistemleri-siemens-delta-schneider-programlama/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">PLC Otomasyon Sistemleri</a>
                    <a href="{SITE_URL}/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Makine Otomasyonu</a>
                    <a href="{SITE_URL}/rehber/endustriyel-otomasyon-fabrika-hat-modernizasyonu-anahtar-teslim/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Endüstriyel Otomasyon</a>
                    <a href="{SITE_URL}/rehber/kompanzasyon-panosu-fiyatlari-harmonik-filtreli-reaktif-guc/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Kompanzasyon Panosu</a>
                    <a href="{SITE_URL}/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Elektrik Panosu İmalatı</a>
                    <a href="{SITE_URL}/rehber/otomasyon-firmalari-turkiye-endustriyel-muhendislik-cozum-ortagi/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Otomasyon Firmaları</a>
                    <a href="{SITE_URL}/rehber/otomasyon-nedir-endustriyel-plc-scada-makine-otomasyon-rehberi/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Otomasyon Sistemleri</a>
                    <a href="{SITE_URL}/hesaplama/" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 text-slate-800 hover:border-sky-500 hover:text-sky-700 transition">Kablo Kesiti &amp; Kompanzasyon Hesaplama</a>
                </div>
            </div>

            <!-- Q&A and Engineering Discussions Section -->
            <section id="soru-cevap-bolumu" class="mt-16 pt-12 border-t border-slate-200">
                <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 mb-8">
                    <div>
                        <div class="flex items-center gap-2 mb-1">
                            <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
                            <span class="text-xs font-black text-sky-600 uppercase tracking-widest">MÜHENDİSLİK TARTIŞMALARI & SORU-CEVAP</span>
                        </div>
                        <h3 class="text-xl sm:text-2xl font-black text-slate-900">Teknik Soru-Cevap & Saha Danışmanlığı</h3>
                    </div>
                    <span class="bg-slate-100 text-slate-700 font-bold text-xs px-3.5 py-1.5 rounded-full border border-slate-200">
                        💬 {len(article_discussions)} Teknik Tartışma
                    </span>
                </div>

                <!-- Discussion Items -->
                <div id="qa-thread-list" class="space-y-6 mb-10">
                    {qa_cards_html if qa_cards_html else '<div class="text-xs text-slate-500 bg-slate-50 p-6 rounded-2xl border border-slate-200 text-center font-medium">Bu rehber için henüz soru sorulmamış. İlk teknik soruyu siz sorun!</div>'}
                </div>

                <!-- User Question Submission Form -->
                <div class="bg-gradient-to-br from-slate-50 to-sky-50/50 p-6 sm:p-8 rounded-3xl border border-sky-200 shadow-sm">
                    <div class="max-w-2xl mb-6">
                        <span class="bg-sky-600 text-white font-black text-[10px] px-2.5 py-1 rounded-full uppercase tracking-wider mb-2 inline-block">MÜHENDİSE DANIŞIN</span>
                        <h4 class="text-lg sm:text-xl font-black text-slate-900 mb-1">Bu Konuda Bir Probleminiz mi Var? Soru Sorun</h4>
                        <p class="text-xs sm:text-sm text-slate-600 font-medium leading-relaxed">
                            Sahada karşılaştığınız arıza, PLC hata kodu veya tasarım sorusunu yazın; GKM Elektrik mühendislik ekibimiz inceleyip ücretsiz yanıtlasın.
                        </p>
                    </div>

                    <form id="user-qa-form" onsubmit="handleUserSubmitQuestion(event, '{article['slug']}', '{article['title']}')" class="space-y-4">
                        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-700 mb-1">Adınız Soyadınız *</label>
                                <input type="text" id="uqa-name" placeholder="Örn: Ahmet Yılmaz" required class="w-full bg-white border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs font-bold text-slate-900 focus:ring-2 focus:ring-sky-500 focus:outline-none">
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-700 mb-1">Şirket / Rol *</label>
                                <input type="text" id="uqa-company" placeholder="Örn: Tesis Bakım Şefi / Fabrika" required class="w-full bg-white border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs font-bold text-slate-900 focus:ring-2 focus:ring-sky-500 focus:outline-none">
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-700 mb-1">WhatsApp / Telefon *</label>
                                <input type="text" id="uqa-phone" placeholder="05XX XXX XX XX" required class="w-full bg-white border border-slate-300 rounded-xl px-3.5 py-2.5 text-xs font-bold text-slate-900 focus:ring-2 focus:ring-sky-500 focus:outline-none">
                            </div>
                        </div>

                        <div>
                            <label class="block text-xs font-bold text-slate-700 mb-1">Sorunuz / Yaşadığınız Teknik Problem *</label>
                            <textarea id="uqa-question" rows="3" placeholder="Örn: Makinemizde servo frenleme anında aşırı gerilim (DC Bus Overvoltage) alıyoruz, parametre veya reaktör seçimi nasıl olmalı?" required class="w-full bg-white border border-slate-300 rounded-xl p-3 text-xs font-medium text-slate-900 focus:ring-2 focus:ring-sky-500 focus:outline-none"></textarea>
                        </div>

                        <label class="flex items-start gap-2.5 text-xs text-slate-700 font-semibold cursor-pointer">
                            <input type="checkbox" required class="mt-0.5 rounded border-slate-300 text-sky-600 focus:ring-sky-500">
                            <span><a href="{SITE_URL}/gizlilik-kvkk/" target="_blank" class="text-sky-700 underline font-bold">6698 Sayılı KVKK Aydınlatma Metni</a>'ni okudum; paylaştığım ad ve iletişim bilgilerimin yalnızca teknik danışmanlık ve teklif dönüşü amacıyla işlenmesine açık rıza veriyorum.</span>
                        </label>

                        <div class="flex flex-col sm:flex-row items-center justify-between gap-4 pt-2">
                            <span class="text-[11px] text-slate-500 font-medium">🔒 Bilgileriniz gizli tutulur, yanıt WhatsApp veya e-posta ile iletilir.</span>
                            <button type="submit" class="w-full sm:w-auto bg-sky-600 hover:bg-sky-500 text-white font-black text-xs py-3 px-6 rounded-xl transition shadow-md shadow-sky-600/20">
                                Sorumu Mühendise İlet ➔
                            </button>
                        </div>
                    </form>

                    <div id="uqa-success-msg" class="mt-4 p-4 rounded-xl bg-emerald-50 border border-emerald-300 text-emerald-900 text-xs hidden">
                        <div class="font-black text-sm mb-1">🎉 Sorunuz Başarıyla Alındı!</div>
                        <p class="mb-3">Mühendislik ekibimiz teknik incelemeyi yapıp yanıtınızı bu sayfada ve WhatsApp numaranıza gönderecektir.</p>
                        <a id="uqa-wa-direct-link" href="#" target="_blank" class="inline-flex items-center gap-1.5 bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs px-3.5 py-2 rounded-lg transition shadow">
                            <span>💬 Bu Soruyu WhatsApp ile Doğrudan Gökmen'e İlet (Öncelikli)</span> ➔
                        </a>
                    </div>
                </div>
            </section>

        </div>
    </main>

    <!-- Fullscreen Image Zoom Lightbox Modal -->
    <div id="lightbox-modal" class="fixed inset-0 bg-slate-950/95 backdrop-blur-md z-50 flex items-center justify-center p-4 hidden" onclick="closeLightbox()">
        <div class="max-w-6xl w-full max-h-[92vh] flex flex-col items-center justify-center relative" onclick="event.stopPropagation()">
            <button onclick="closeLightbox()" class="absolute -top-11 right-0 text-white hover:text-sky-400 text-lg font-black">✕ Kapat</button>
            <img id="lightbox-img" src="" alt="Büyütülmüş Ekran Görüntüsü" class="max-w-full max-h-[82vh] rounded-2xl object-contain shadow-2xl border border-white/20">
            <p id="lightbox-caption" class="text-white text-xs sm:text-sm font-bold mt-3 text-center max-w-3xl"></p>
        </div>
    </div>
    <script>
    function openLightbox(imgSrc, caption) {{
        document.getElementById('lightbox-img').src = imgSrc;
        document.getElementById('lightbox-caption').textContent = caption || '';
        document.getElementById('lightbox-modal').classList.remove('hidden');
    }}
    function closeLightbox() {{
        document.getElementById('lightbox-modal').classList.add('hidden');
    }}
    </script>

    {footer}

    <!-- Client-Side Q&A Form Script with LocalStorage Persistence -->
    <script>
    function handleUserSubmitQuestion(e, slug, articleTitle) {{
        e.preventDefault();
        const name = document.getElementById('uqa-name').value.trim();
        const company = document.getElementById('uqa-company').value.trim();
        const phone = document.getElementById('uqa-phone').value.trim();
        const question = document.getElementById('uqa-question').value.trim();

        if (!name || !phone || !question) return;

        const newQ = {{
            id: 'user-' + Date.now(),
            slug: slug,
            author_name: name,
            company: company,
            phone: phone,
            date: new Date().toLocaleDateString('tr-TR'),
            question: question,
            is_user_submitted: true,
            replies: []
        }};

        // Store in localStorage for admin panel & persistence
        let userQuestions = [];
        try {{
            const stored = localStorage.getItem('gkm_user_questions');
            if (stored) userQuestions = JSON.parse(stored);
        }} catch(e) {{}}
        userQuestions.push(newQ);
        localStorage.setItem('gkm_user_questions', JSON.stringify(userQuestions));

        // Add live to current DOM thread
        const threadList = document.getElementById('qa-thread-list');
        const newCard = document.createElement('div');
        newCard.className = "bg-amber-50/80 rounded-2xl border border-amber-300 p-5 sm:p-6 transition";
        newCard.innerHTML = `
            <div class="flex items-center justify-between gap-2 mb-2">
                <div class="flex items-center gap-2">
                    <span class="w-8 h-8 rounded-full bg-amber-200 text-amber-800 flex items-center justify-center font-black text-xs">
                        ${{name.charAt(0)}}
                    </span>
                    <div>
                        <span class="font-black text-slate-900 text-xs sm:text-sm block">${{name}}</span>
                        <span class="text-[11px] text-amber-700 font-semibold">${{company}} (Yeni)</span>
                    </div>
                </div>
                <span class="bg-amber-200 text-amber-900 text-[10px] font-black px-2 py-0.5 rounded-full uppercase">🕒 Cevap Bekliyor</span>
            </div>
            <p class="text-slate-800 text-xs sm:text-sm font-semibold mt-2 mb-2 bg-white p-3.5 rounded-xl border border-amber-200">
                ❓ ${{question}}
            </p>
            <p class="text-[11px] text-slate-500 italic">Mühendislerimiz sorunuzu inceleyip 24 saat içinde yanıtlayacaktır.</p>
        `;
        threadList.appendChild(newCard);

        // Prepare WhatsApp link
        const waText = encodeURIComponent(`Merhaba GKM Elektrik, '${{articleTitle}}' yazınız üzerinden soru sordum:\n\nAd: ${{name}}\nFirma: ${{company}}\nSoru: ${{question}}\n\nTeknik yanıtınızı rica ederim.`);
        const waLink = `https://wa.me/{WHATSAPP_PHONE}?text=${{waText}}`;
        document.getElementById('uqa-wa-direct-link').href = waLink;

        // Reset form & show success
        document.getElementById('user-qa-form').reset();
        document.getElementById('uqa-success-msg').classList.remove('hidden');
    }}
    </script>

</body>
</html>
    """


def build_sitemap(articles):
    today = datetime.now().strftime("%Y-%m-%d")
    urls = [
        f"""  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>""",
        f"""  <url>
    <loc>{SITE_URL}/hesaplama/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>""",
        f"""  <url>
    <loc>{SITE_URL}/isletme-yazilimlari-web/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>""",
        f"""  <url>
    <loc>{SITE_URL}/projeler/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>""",
        f"""  <url>
    <loc>{SITE_URL}/hizmet-bolgeleri/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>"""
    ]

    for region in REGIONS:
        urls.append(f"""  <url>
    <loc>{SITE_URL}/bolge/{region['slug']}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.85</priority>
  </url>""")

    for tool in TOOLS:
        urls.append(f"""  <url>
    <loc>{SITE_URL}/arac/{tool['slug']}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>""")

    for cat_key in CATEGORIES.keys():
        urls.append(f"""  <url>
    <loc>{SITE_URL}/{cat_key}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.9</priority>
  </url>""")

    for a in articles:
        date_val = a.get("date", today)
        urls.append(f"""  <url>
    <loc>{SITE_URL}/rehber/{a['slug']}/</loc>
    <lastmod>{date_val}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>""")

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(urls)}
</urlset>
"""


def build_robots_txt():
    return f"""# GKM Elektrik & Mühendislik Robots Policy
User-agent: Googlebot
Allow: /

User-agent: Googlebot-Image
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Yandex
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

# Block admin panel from crawling
User-agent: *
Disallow: /admin/
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""


def build_kvkk_page():
    """Generate 6698 KVKK, Cookie Policy, and Legal Disclosure page."""
    header = get_base_header(active_nav="")
    footer = get_base_footer()
    return f"""<!DOCTYPE html>
<html lang="tr" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KVKK Aydınlatma Metni, Gizlilik &amp; Çerez Politikası | GKM Elektrik &amp; Mühendislik</title>
    <meta name="description" content="6698 Sayılı KVKK Aydınlatma Metni, Çerez (Cookie) Bilgilendirmesi ve GKM Elektrik Mühendislik künye/iletişim bilgileri.">
    <link rel="icon" href="{SITE_URL}/favicon.ico" sizes="any">
    <link rel="icon" type="image/png" sizes="192x192" href="{SITE_URL}/assets/favicon-192.png">
    <link rel="canonical" href="{SITE_URL}/gizlilik-kvkk/">
    <meta property="og:type" content="website">
    <meta property="og:title" content="KVKK Aydınlatma Metni, Gizlilik &amp; Çerez Politikası | GKM Elektrik">
    <meta property="og:image" content="{SITE_URL}/assets/hero_plc.jpg">
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
        body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col justify-between">
    {header}
    <main class="max-w-4xl mx-auto px-4 sm:px-6 py-12 flex-1 w-full">
        <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-10 shadow-sm space-y-6 text-sm leading-relaxed text-slate-700">
            <h1 class="text-2xl sm:text-3xl font-black text-slate-950">KVKK Aydınlatma Metni, Gizlilik &amp; Çerez Politikası</h1>
            <p><strong>1. Veri Sorumlusu ve Künye (6698 Sayılı KVKK &amp; 6563 Sayılı Kanun):</strong><br>
            İşletme / Veri Sorumlusu: <strong>GKM Elektrik &amp; Mühendislik (Muhammet Mustafa Gökmen)</strong><br>
            Adres: Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya<br>
            Telefon / WhatsApp: +90 537 702 99 54 • Web: <a href="{SITE_URL}/" class="text-sky-700 underline">{SITE_URL}/</a></p>

            <p><strong>2. Hangi Kişisel Veriler Hangi Amaçla İşlenir?</strong><br>
            Bu internet sitesinde doğrudan çevrim içi kredi kartı tahsilatı veya mesafeli satış yapılmamaktadır. Yalnızca "Teknik Soru Sor" formunu veya WhatsApp/telefon iletişim kanallarını kendi rızanızla kullandığınızda paylaştığınız Ad-Soyad, Firma Adı, Telefon Numarası ve teknik soru bilgileri; tarafınıza mühendislik desteği ve proje teklifi sunmak amacıyla sınırlı olarak işlenir ve üçüncü kişilere reklam amacıyla satılmaz/aktarılmaz.</p>

            <p><strong>3. Çerez (Cookie) ve Yerel Bellek Politikası:</strong><br>
            Sitemizde reklam, davranışsal takip veya üçüncü taraf pazarlama çerezleri kullanılmamaktadır. Yalnızca teknik soru formunu doldurduğunuzda girdiğiniz sorunun ekranınızda kaybolmaması için tarayıcınızın yerel depolama alanı (<code>localStorage</code>) kullanılabilir; bu veriyi istediğiniz an tarayıcı ayarlarından silebilirsiniz.</p>

            <p><strong>4. KVKK Madde 11 Kapsamındaki Haklarınız:</strong><br>
            6698 sayılı Kanun'un 11. maddesi uyarınca kişisel verilerinizin işlenip işlenmediğini öğrenme, düzeltilmesini veya silinmesini talep etme haklarınız için +90 537 702 99 54 numaralı hattan veya yukarıdaki açık adresimiz üzerinden bizimle iletişime geçebilirsiniz.</p>
        </div>
    </main>
    {footer}
</body>
</html>"""


def compile_site():
    print("[SSG] Derleme baslatildi...")
    articles = load_all_articles()
    discussions = load_discussions()
    projects = load_projects()
    print(f"[SSG] Yuklenen makale: {len(articles)}, Tartisma: {len(discussions)}, Vaka Projesi: {len(projects)}")

    # Clean and prepare dist directory
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)

    header = get_base_header(active_nav="")
    footer = get_base_footer()

    # 1. Homepage
    home_html = build_homepage(articles)
    with open(os.path.join(DIST_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(home_html)
    print(" -> index.html olusturuldu.")

    # 2. Categories
    for cat_key in CATEGORIES.keys():
        cat_dir = os.path.join(DIST_DIR, cat_key)
        os.makedirs(cat_dir, exist_ok=True)
        cat_html = build_category_page(cat_key, articles)
        with open(os.path.join(cat_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(cat_html)
        print(f" -> /{cat_key}/index.html olusturuldu.")

    # 3. Individual Guide / Article pages with Q&A
    for a in articles:
        art_dir = os.path.join(DIST_DIR, "rehber", a["slug"])
        os.makedirs(art_dir, exist_ok=True)
        art_html = build_article_page(a, discussions)
        with open(os.path.join(art_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(art_html)
    print(f" -> {len(articles)} adet /rehber/[slug]/ sayfasi (Soru-Cevap dahil) olusturuldu.")

    # 4. Interactive Engineering Calculators (/hesaplama/)
    calc_dir = os.path.join(DIST_DIR, "hesaplama")
    os.makedirs(calc_dir, exist_ok=True)
    calc_header = get_base_header(active_nav="hesaplama")
    calc_html = generate_calculators_page(SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, calc_header, footer)
    with open(os.path.join(calc_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(calc_html)
    print(" -> /hesaplama/index.html (3 Mühendislik Hesaplayıcı) olusturuldu.")

    # 5. Real-World Projects & Case Studies (/projeler/)
    proj_dir = os.path.join(DIST_DIR, "projeler")
    os.makedirs(proj_dir, exist_ok=True)
    proj_header = get_base_header(active_nav="projeler")
    proj_html = generate_projects_page(SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, proj_header, footer, projects)
    with open(os.path.join(proj_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(proj_html)
    print(" -> /projeler/index.html (Vaka Analizleri & Proje Galerisi) olusturuldu.")

    # 5.5 Sakarya Business Software & Live Web Demos (/isletme-yazilimlari-web/)
    sw_dir = os.path.join(DIST_DIR, "isletme-yazilimlari-web")
    os.makedirs(sw_dir, exist_ok=True)
    sw_header = get_base_header(active_nav="isletme-yazilimlari-web")
    sw_html = generate_software_page(SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, sw_header, footer)
    with open(os.path.join(sw_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(sw_html)
    print(" -> /isletme-yazilimlari-web/index.html (İşletme Yazılımları & Web Demoları) olusturuldu.")

    # 6. Admin Panel (/admin/) & KVKK / Gizlilik (/gizlilik-kvkk/)
    regions_dir = os.path.join(DIST_DIR, "hizmet-bolgeleri")
    os.makedirs(regions_dir, exist_ok=True)
    with open(os.path.join(regions_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(generate_regions_hub_page(SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, header, footer))
    print(" -> /hizmet-bolgeleri/index.html olusturuldu.")

    for region in REGIONS:
        reg_dir = os.path.join(DIST_DIR, "bolge", str(region["slug"]))
        os.makedirs(reg_dir, exist_ok=True)
        with open(os.path.join(reg_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(generate_region_detail_page(region, SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, header, footer))
    print(f" -> {len(REGIONS)} adet /bolge/[slug]/ bolgesel hizmet sayfasi olusturuldu.")

    for tool in TOOLS:
        tool_dir = os.path.join(DIST_DIR, "arac", str(tool["slug"]))
        os.makedirs(tool_dir, exist_ok=True)
        with open(os.path.join(tool_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(generate_tool_page(tool, SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, calc_header, footer))
    print(f" -> {len(TOOLS)} adet /arac/[slug]/ muhendislik hesaplama araci olusturuldu.")

    kvkk_dir = os.path.join(DIST_DIR, "gizlilik-kvkk")
    os.makedirs(kvkk_dir, exist_ok=True)
    with open(os.path.join(kvkk_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_kvkk_page())
    print(" -> /gizlilik-kvkk/index.html (KVKK & Gizlilik Politikası) olusturuldu.")

    admin_dir = os.path.join(DIST_DIR, "admin")
    os.makedirs(admin_dir, exist_ok=True)
    admin_header = get_base_header(active_nav="")
    discussions_json_str = json.dumps(discussions, ensure_ascii=False)
    admin_html = generate_admin_page(SITE_URL, MAIN_WEBSITE, WHATSAPP_PHONE, PHONE_DISPLAY, admin_header, footer, discussions_json_str)
    with open(os.path.join(admin_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(admin_html)
    print(" -> /admin/index.html (Yönetici & Soru Paneli) olusturuldu.")

    # 7. Sitemap & Robots
    with open(os.path.join(DIST_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(build_sitemap(articles))
    print(" -> sitemap.xml olusturuldu.")

    with open(os.path.join(DIST_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(build_robots_txt())
    print(" -> robots.txt olusturuldu.")

    llms_txt = f"""# GKM Elektrik & Mühendislik Otomasyon Sistemleri
> Sakarya (Geyve / Adapazarı / Hendek / Arifiye), Kocaeli/Gebze, Düzce, Bolu, Bursa, İstanbul ve Türkiye geneli endüstriyel makine otomasyonu, PLC/SCADA yazılımı, soğuk hava deposu otomasyonu ve IEC 61439 tip testli elektrik panosu imalatı.

## Ana Hizmet Kategorileri
- [Makine Otomasyonu & Servo/HMI]({SITE_URL}/makine-otomasyonu/)
- [PLC Programlama & SCADA Yazılım]({SITE_URL}/plc-scada-yazilim/)
- [Elektrik Panosu İmalatı (IEC 61439 / ADP / MCC)]({SITE_URL}/elektrik-panosu-salt/)
- [Endüstriyel PCB & Gömülü Sistemler]({SITE_URL}/pcb-elektronik-tasarim/)
- [Hizmet Bölgelerimiz (14 Sanayi Bölgesi / OSB)]({SITE_URL}/hizmet-bolgeleri/)

## Ücretsiz Mühendislik Hesaplama Araçları
- [Motor Akımı, Sigorta, Kontaktör & Kablo Kesiti Hesaplayıcı]({SITE_URL}/arac/motor-akimi-ve-sigorta-hesaplama/)
- [Soğuk Oda Kapasite (kW / BTU / HP) Hesaplayıcı]({SITE_URL}/arac/soguk-oda-kapasite-hesaplama/)
- [Kompanzasyon kVAr & Reaktif Ceza Riski Hesaplayıcı]({SITE_URL}/arac/kompanzasyon-kvar-hesaplama/)
- [Tüm Mühendislik Hesaplayıcıları]({SITE_URL}/hesaplama/)

## İletişim & Resmi Web Sitesi
- Resmi E-Ticaret & Şalt Mağazası: {MAIN_WEBSITE}
- Telefon / WhatsApp: +90 537 702 99 54
- Adres: Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya
"""
    with open(os.path.join(DIST_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt)
    print(" -> llms.txt olusturuldu.")

    # CNAME for Custom Subdomain (muhendislik.gkmelektrik.com)
    with open(os.path.join(DIST_DIR, "CNAME"), "w", encoding="utf-8") as f:
        f.write(CUSTOM_DOMAIN.strip() + "\n")
    print(f" -> CNAME ({CUSTOM_DOMAIN}) olusturuldu.")

    # 8. Copy Assets into dist/assets (including subdirectories like brands/)
    dist_assets = os.path.join(DIST_DIR, "assets")
    os.makedirs(dist_assets, exist_ok=True)
    if os.path.exists(ASSETS_DIR):
        for item in os.listdir(ASSETS_DIR):
            src_item = os.path.join(ASSETS_DIR, item)
            dst_item = os.path.join(dist_assets, item)
            if os.path.isdir(src_item):
                if os.path.exists(dst_item):
                    shutil.rmtree(dst_item)
                shutil.copytree(src_item, dst_item)
            else:
                shutil.copy2(src_item, dst_item)
    print(" -> assets kopyalandi.")

    # 8b. Build 12 Turkish Web Demos + Verification files into dist/ before mirroring to docs/
    import web_demos_builder
    web_demos_builder.build_edition(os.path.join(DIST_DIR, "web-tasarim"), "tr")
    with open(os.path.join(DIST_DIR, "googleceb8f1f96e0d3c24.html"), "w", encoding="utf-8") as f:
        f.write("google-site-verification: googleceb8f1f96e0d3c24.html")
    with open(os.path.join(DIST_DIR, "a7f9c2e4b8d14f6a9c3e5b7d2a4f6c8e.txt"), "w", encoding="utf-8") as f:
        f.write("a7f9c2e4b8d14f6a9c3e5b7d2a4f6c8e")
    fav_src = os.path.join(ASSETS_DIR, "favicon.ico")
    if os.path.exists(fav_src):
        shutil.copy2(fav_src, os.path.join(DIST_DIR, "favicon.ico"))

    # 9. Mirror to /docs for GitHub Pages
    if os.path.exists(DOCS_DIR):
        shutil.rmtree(DOCS_DIR)
    shutil.copytree(DIST_DIR, DOCS_DIR)
    print(f" -> docs/ klasorune tam ayna senkronizasyonu tamamlandi.")
    print("[SSG] Site derlemesi basariyla tamamlandi!")


if __name__ == "__main__":
    compile_site()
