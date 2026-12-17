---
title: "Endüstriyel Adaptör ve Güç Kaynağı Test Sistemi: Seri Port, Akım-Gerilim Ölçümü ve Otomatik Kalite Kontrol Yazılımı"
summary: "Elektronik üretim hatları için akım/voltaj yük testi, 24V aşırı voltaj MOSFET koruması, vardiya raporlama ve anlık PASS/FAIL kalite kontrol test cihazı ve yazılımı."
category: "pcb-elektronik-tasarim"
category_title: "PCB & Elektronik Tasarım"
slug: "adaptor-ve-guc-kaynagi-otomatik-test-cihazi-yazilimi"
date: "2026-12-17"
reading_time: "8 dk okuma"
target_audience: "Elektronik Üreticileri, Ar-Ge & Kalite Kontrol Mühendisleri"
diagram_type: "pcb_stackup"
cta_headline: "Üretim Hattınıza Özel Donanım + Test Yazılımı Yaptırın"
cta_text: "Adaptör, LED sürücü, PCB kart ve güç kaynakları için sensörlü otomatik test istasyonu ve masaüstü raporlama yazılımı geliştiriyoruz."
---

## Seri Üretim Hatları İçin Donanım + Masaüstü Adaptör Test Sistemi

Güç kaynağı, adaptör ve LED sürücü imalatında her ürünün yük altında voltaj kararlılığı, akım çekişi ve kısa devre/aşırı voltaj davranışının operatör hatası olmadan doğrulanması gerekir. **GKM Elektrik & Mühendislik**, seri port (COM) üzerinden haberleşen sensörlü test donanımını ve masaüstü kalite kontrol yazılımını anahtar teslim geliştirir.

### Teknik Mimari ve Koruma Katmanları

1. **Canlı Yük Testi ve Otomatik PASS / FAIL Kararı:**
   Taş direnç / elektronik yük üzerinden geçen akım (ör. 1.46A) ve bara gerilimi (10.32V / 9W sınıfı) INA219 hassas akım-gerilim sensörü ile okunur; tolerans içindeyse ekranda anında **PASS (GEÇTİ)** sonucu verilir.

2. **24V Aşırı Voltaj Tespiti & MOSFET Donanım Koruması:**
   Test istasyonuna yanlışlıkla yüksek voltajlı (ör. 24V) adaptör bağlandığında devre anında korumaya alınır, MOSFET yükü tetiklenmez (0.00A) ve ölçüm kartları yanmaktan korunur.

3. **Operatör, Vardiya ve Seri Port Telemetri Kaydı:**
   Her test operatör kodu, vardiya ve canlı COM port günlüğü ile veritabanına işlenir.
