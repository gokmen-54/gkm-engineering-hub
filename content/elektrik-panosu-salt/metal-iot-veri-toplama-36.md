---
title: "Ağır Sanayi ve Metal Şekillendirme Fabrikalarında Modbus TCP ve Profinet Üzerinden Gerçek Zamanlı Veri Toplama ve IoT İzleme"
summary: "Ağır Sanayi ve Metal Şekillendirme Fabrikalarında üretim verimliliğini artıran, duruş sürelerini sıfıra indiren ve uluslararası endüstriyel normlara uygun teknik mühendislik ve otomasyon çözümleri."
category: "elektrik-panosu-salt"
category_title: "Elektrik Panosu & Şalt"
slug: "metal-iot-veri-toplama-36"
date: "2026-11-19"
reading_time: "8 dk okuma"
target_audience: "Tesis Müdürleri, Fabrika Bakım Şefleri ve Makine İmalatçıları"
diagram_type: "detuned_reactor"
cta_headline: "Ağır Sanayi ve Metal Şekillendirme Fabrikalarında Otomasyon veya Pano Projeniz mi Var?"
cta_text: "GKM Elektrik uzman mühendis kadrosuyla projenizin elektrik şeması, pano imalatı ve yazılım devreye alma süreçlerini anahtar teslim üstlenir. WhatsApp'tan danışın."
---


## Fabrikalarda Enerji Maliyetleri ve Dijitalleşme İhtiyacı

Sanayi tesislerinde elektrik faturalarının en büyük kalemini motorlar, kompresörler, fırınlar ve soğutma grupları oluşturur. Tesislerde yaşanan görünmeyen enerji kayıpları, hatalı reaktif güç kompanzasyonu ve tepe güç (demant) aşımları yüz binlerce liralık ek cezalara yol açmaktadır.

**GKM Elektrik Endüstriyel IoT ve SCADA çözümleri**, tesisteki tüm trafoları, ana panoları, dağıtım hatlarını ve makineleri tek ekranda toplayarak enerji verimliliğini gerçek zamanlı olarak yönetilebilir hale getirir.

---

## Modbus TCP ve MQTT ile Uçtan Uca Veri Mimarisi

Modern bir endüstriyel veri toplama mimarisinde şu katmanlar bulunur:

1. **Saha Seviyesi (Field Level):**
   - Ray tipi enerji analizörleri (Akım, Gerilim, Cos φ, THD-I, THD-V, Aktif/Reaktif Güç)
   - RS-485 2 telli Twisted Pair kablolama üzerinden Modbus RTU protokolü (9600-115200 baud).

2. **Kenar Ağ Geçidi (Edge Gateway - GKM Smart Box):**
   - Modbus RTU verilerini toplayıp yerel ağda Modbus TCP veya hafif JSON formatında MQTT protokolüne çeviren endüstriyel gateway.
   - İnternet kesintilerine karşı yerel SQLite hafızasında 30 güne kadar veri saklama (Store and Forward).

3. **Merkezi SCADA ve Bulut İzleme:**
   - Ignition SCADA, Siemens WinCC veya lokal Node-RED panelleri.
   - Otomatik SMS ve Telegram botu: Reaktif oran (endüktif %20, kapasitif %15 sınırlarına yaklaştığında) anında bakım şefine alarm iletilir.

---

## Yatırımın Geri Dönüşü (ROI)

Tesis genelinde devreye aldığımız SCADA ve enerji takip sistemleri ortalama **3 ila 6 ay** içerisinde kendini amorti etmektedir:
- Reaktif ceza riskinin %100 ortadan kalkması,
- Mesai dışı boşta çalışan kompresör ve hatların anında tespiti,
- Trafo harmonik yüklenmelerinin izlenerek trafo ömrünün korunması.

