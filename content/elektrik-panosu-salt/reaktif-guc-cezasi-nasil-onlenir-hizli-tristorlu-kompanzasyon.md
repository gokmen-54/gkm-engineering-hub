---
title: "Fabrikalarda Reaktif Güç Cezasını Sıfırlama Yöntemi: Hızlı Tristörlü Kompanzasyon ve Rezonans Koruması"
summary: "Punta kaynağı, vinç ve asansör gibi dinamik yüklerde klasik kontaktörlerin yetersizliği; sıfır geçişli tristör anahtarlama ve indüktif/kapasitif ceza önleme rehberi."
category: "elektrik-panosu-salt"
category_title: "Elektrik Panosu & Şalt"
slug: "reaktif-guc-cezasi-nasil-onlenir-hizli-tristorlu-kompanzasyon"
date: "2026-11-17"
reading_time: "7 dk okuma"
target_audience: "Tesis Müdürleri & Enerji Yöneticileri"
diagram_type: "detuned_reactor"
cta_headline: "Faturanıza Yansıyan Reaktif Ceza Bedelini Sıfırlayın"
cta_text: "Tesisinizde harmonik ve güç analizi yapıp, ceza garantili tristörlü kompanzasyon panosu projelendiriyoruz."
---


## Reaktif Güç ve Harmonik Rezonansın Tehlikeleri

Modern fabrikalarda inverterler (VFD motor sürücüleri), indüksiyon ocakları, UPS kesintisiz güç kaynakları ve LED aydınlatmalar gibi non-lineer yükler şebekeden saf sinüs şeklinde akım çekmez. Bu durum şebekede **3., 5., 7., 11. ve 13. harmonik akımlarının** oluşmasına sebep olur.

Klasik (filtresiz) kompanzasyon panolarında kullanılan kondansatörler, şebeke trafosunun endüktansı ile belirli bir harmonik frekansında (çoğunlukla 5. harmonik olan 250 Hz civarında) **paralel rezonansa** girer. Rezonans anında:
- Gerilim dalgası aşırı bozulur,
- Kondansatörler aşırı ısınır, şişer veya patlar,
- Elektronik kartlar, PLC'ler ve sensörler arızalanır,
- Faturada yüksek endüktif/kapasitif cezalar yazılır.

---

## De-Tuned (Harmonik Filtreli) Kompanzasyon Çözümü

GKM Elektrik olarak ürettiğimiz kompanzasyon panolarında, her kondansatör kademesinin önüne seri olarak **De-Tuned Harmonik Filtre Reaktörü** yerleştirilir.

### Neden %7 (189 Hz) Reaktör?
- Şebeke temel frekansı: 50 Hz.
- Şebekede en tehlikeli harmonik: 5. harmonik (250 Hz).
- Rezonans frekansı: fr = 50 / sqrt(p) = 50 / sqrt(0.07) ≈ 189 Hz.

Rezonans frekansı (189 Hz), sistemdeki hiçbir harmonik frekansıyla (150 Hz, 250 Hz, 350 Hz) çakışmadığı için sistem rezonansa giremez. 189 Hz'in üzerindeki tüm frekanslarda sistem **endüktif** davrandığından, kondansatörler harmonik akımlarından korunur.

---

## Tristörlü (Hızlı) Kompanzasyon Ne Zaman Gereklidir?

Punta kaynak makineleri, presler, asansörler ve vinçler gibi yüklerin saniyeler içinde devreye girip çıktığı dinamik tesislerde mekanik kontaktörler yetersiz kalır (kontaktör çekme süresi 100-200 ms, deşarj süresi ise dakikalar alır).

**Tristörlü dinamik kompanzasyon panolarımız:**
- Sıfır geçişli (Zero-Crossing) anahtarlama yapar.
- Şebekeye ark ve darbe bindirmeden **20 milisaniye (1 periyot)** içinde devreye girip çıkar.
- Sonsuz anahtarlama ömrü sunar ve reaktif cezayı kesin olarak sıfırlar.

