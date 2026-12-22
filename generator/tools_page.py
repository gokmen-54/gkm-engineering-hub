"""Standalone high-intent engineering calculator pages (/arac/<slug>/).

Each tool targets everyday Turkish engineering search queries with instant
client-side calculations, reference tables, FAQPage JSON-LD, and internal links.
"""

from __future__ import annotations

import html
import json
import urllib.parse
from typing import Dict, List


TOOLS: List[Dict[str, object]] = [
    {
        "slug": "motor-akimi-ve-sigorta-hesaplama",
        "title": "Motor Akımı, Sigorta, Kontaktör & Kablo Kesiti Hesaplama | GKM Mühendislik",
        "h1": "3 Faz & 1 Faz Motor Akımı, Sigorta, Kontaktör ve Kablo Kesiti Hesaplayıcı",
        "meta_desc": "Ücretsiz motor akımı (kW - Amper) hesaplama aracı: motor gücüne göre nominal akım, termik şalter, kontaktör ve kablo kesiti seçimi + hazır kW/Amper tablosu.",
        "lead": "Motor gücünü (kW) ve yol verme tipini seçin; nominal çekilen akımı, önerilen sigorta/termik şalteri, kontaktör değerini ve bakır kablo kesitini saniyede hesaplayın.",
        "pillars": [
            ("IEC 61439 Tip Testli Pano & MCC İmalatı", "/rehber/elektrik-panosu-imalati-iec-61439-adp-mcc-tip-testli-pano/"),
            ("Makine Otomasyonu & Servo/VFD Çözümleri", "/rehber/makine-otomasyonu-ozel-makine-servo-hmi-yazilim-cozumleri/"),
            ("MCC Motor Kontrol Panosu Seçim Rehberi", "/rehber/mcc-motor-kontrol-panosu-soft-starter-ve-vfd-secim-rehberi/"),
        ],
        "faq": [
            ("15 kW 3 faz motor kaç amper çeker?", "400V şebekede cos φ = 0.85 ve %90 verim kabulüyle 15 kW asenkron motor yaklaşık 28.3 A nominal akım çeker."),
            ("Motorlarda yıldız-üçgen mi yoksa VFD sürücü mü tercih edilmeli?", "Pompa, fan ve konveyör gibi değişken yüklerde VFD (invertör) hem kalkış akımını düşürür hem de ciddi enerji tasarrufu sağlar."),
        ],
    },
    {
        "slug": "soguk-oda-kapasite-hesaplama",
        "title": "Soğuk Oda Kapasite Hesaplama (kW / BTU) & Soğutma Yükü | GKM Mühendislik",
        "h1": "Soğuk Oda & Soğuk Hava Deposu Kapasite (kW / BTU) Hesaplayıcı",
        "meta_desc": "Ücretsiz soğuk oda soğutma kapasitesi hesaplama aracı: depo hacmi (m³), hedef sıcaklık (+4°C / -18°C) ve günlük ürün girişine göre kW, BTU/h ve HP hesabı.",
        "lead": "Deponuzun hacmini (m³), muhafaza sıcaklığını ve günlük ürün girişini girin; tahmini soğutma yükünü (kW / BTU/h) ve PLC/akıllı defrost enerji tasarruf potansiyelini görün.",
        "pillars": [
            ("Soğuk Hava Deposu PLC & SCADA Otomasyonu", "/rehber/soguk-hava-deposu-merkezi-plc-ve-scada-sicaklik-takip-otomasyonu/"),
            ("Soğuk Oda Uzaktan Sıcaklık Takip Panosu", "/rehber/soguk-oda-otomasyonu-plc-scada-uzaktan-izleme-panosu/"),
            ("Geyve & Pamukova Soğuk Hava Hizmetleri", "/bolge/geyve-elektrikci-soguk-hava-otomasyonu/"),
        ],
        "faq": [
            ("100 m³ -18°C donuk soğuk oda için ortalama kaç kW soğutma gücü gerekir?", "İzolasyon kalınlığı ve günlük ürün girişine bağlı olarak genellikle 4.5 – 6.5 kW (yaklaşık 15.000 – 22.000 BTU/h) soğutma kapasitesi gerekir."),
            ("Soğuk oda PLC otomasyonu elektrik faturasını ne kadar düşürür?", "Kompresör kaskad kontrolü, akıllı defrost ve VFD fan hız kontrolü ile klasik panolara kıyasla %20–28 elektrik tasarrufu sağlanabilir."),
        ],
    },
    {
        "slug": "kompanzasyon-kvar-hesaplama",
        "title": "Kompanzasyon kVAr Hesaplama & Reaktif Ceza Riski Aracı | GKM Mühendislik",
        "h1": "Kompanzasyon Kondansatör Gücü (kVAr) & Reaktif Ceza Hesaplayıcı",
        "meta_desc": "Ücretsiz kompanzasyon kVAr hesaplama aracı: aktif güç (kW), mevcut cos φ ve hedef cos φ değerine göre gereken kondansatör gücünü ve reaktif ceza riskini hesaplayın.",
        "lead": "Tesisinizin aktif gücünü (kW) ve mevcut cos φ değerini girin; reaktif güç cezasından kurtulmak için gereken kVAr kondansatör kapasitesini anında öğrenin.",
        "pillars": [
            ("Harmonik Filtreli Kompanzasyon Panosu Hesabı", "/rehber/harmonik-filtreli-kompanzasyon-panosu-hesabi-ve-imalati/"),
            ("Reaktif Güç Cezası Nasıl Önlenir?", "/rehber/reaktif-guc-cezasi-nasil-onlenir-hizli-tristorlu-kompanzasyon/"),
            ("Kompanzasyon Panosu Bakımı (Sakarya & OSB)", "/rehber/kompanzasyon-panosu-bakimi-sakarya-reaktif-ceza-onleme/"),
        ],
        "faq": [
            ("Türkiye'de reaktif güç cezası sınırı nedir?", "50 kVA ve üzeri sözleşme gücüne sahip tesislerde aylık aktif tüketimin %20'sini aşan endüktif veya %15'ini aşan kapasitif reaktif tüketim faturaya ceza olarak yansır."),
            ("VFD sürücülü fabrikalarda neden harmonik filtreli kompanzasyon gerekir?", "İnvertör ve kaynak makineleri şebekede harmonik üretir; reaktörsüz standart kondansatörler kısa sürede şişer ve patlar."),
        ],
    },
]


def _render_tool_head(site_url: str, title: str, desc: str, canonical: str, schema_json: str) -> str:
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


def _motor_widget_html() -> str:
    rows = [
        ("1.5 kW", "3.2 A", "6 A", "9 A", "3x1.5 mm²"),
        ("3 kW", "6.1 A", "10 A", "12 A", "4x1.5 mm²"),
        ("4 kW", "8.0 A", "16 A", "18 A", "4x2.5 mm²"),
        ("5.5 kW", "10.8 A", "16 A", "25 A", "4x2.5 mm²"),
        ("7.5 kW", "14.4 A", "20 A", "25 A", "4x4 mm²"),
        ("11 kW", "20.8 A", "32 A", "32 A", "4x6 mm²"),
        ("15 kW", "28.3 A", "40 A", "40 A", "4x10 mm²"),
        ("18.5 kW", "34.9 A", "50 A", "50 A", "4x10 mm²"),
        ("22 kW", "41.5 A", "63 A", "65 A", "4x16 mm²"),
        ("30 kW", "56.6 A", "80 A", "80 A", "4x25 mm²"),
        ("45 kW", "84.9 A", "125 A", "115 A", "4x35 mm²"),
    ]
    table_rows = "".join(
        f'<tr class="border-b border-slate-100 hover:bg-slate-50"><td class="py-2 px-3 font-bold text-slate-900">{r[0]}</td><td class="py-2 px-3 text-sky-700 font-bold">{r[1]}</td><td class="py-2 px-3">{r[2]}</td><td class="py-2 px-3">{r[3]}</td><td class="py-2 px-3">{r[4]}</td></tr>'
        for r in rows
    )
    return f"""
    <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Motor Gücü (kW)</label>
                    <input id="m_kw" type="number" step="0.1" min="0.25" value="15" oninput="calcMotor()" class="w-full rounded-xl border border-slate-300 px-4 py-2.5 font-bold text-slate-900 focus:border-sky-500 focus:outline-none">
                </div>
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Şebeke</label>
                        <select id="m_volt" onchange="calcMotor()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                            <option value="400" selected>3 Faz 400V</option>
                            <option value="230">1 Faz 230V</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Yol Verme</label>
                        <select id="m_start" onchange="calcMotor()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                            <option value="dol">Direkt (DOL)</option>
                            <option value="yd">Yıldız - Üçgen</option>
                            <option value="vfd">VFD (İnvertör)</option>
                        </select>
                    </div>
                </div>
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">cos φ</label>
                        <input id="m_cos" type="number" step="0.01" min="0.5" max="1" value="0.85" oninput="calcMotor()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold">
                    </div>
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Verim (η)</label>
                        <input id="m_eff" type="number" step="0.01" min="0.5" max="1" value="0.90" oninput="calcMotor()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold">
                    </div>
                </div>
            </div>
            <div class="bg-[#001c30] text-white rounded-2xl p-6 flex flex-col justify-between space-y-4">
                <div>
                    <div class="text-xs font-bold uppercase tracking-wider text-sky-400 mb-1">Hesaplanan Nominal Motor Akımı</div>
                    <div id="m_res_amp" class="text-4xl font-black text-amber-400">28.3 A</div>
                </div>
                <div class="grid grid-cols-2 gap-3 text-xs">
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Önerilen Şalter / Sigorta</span>
                        <strong id="m_res_brk" class="text-base text-white">40 A</strong>
                    </div>
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Kontaktör / Sürücü</span>
                        <strong id="m_res_con" class="text-base text-white">40 A</strong>
                    </div>
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Önerilen Bakır Kablo</span>
                        <strong id="m_res_cab" class="text-base text-emerald-400">4x10 mm²</strong>
                    </div>
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Faz / Kalkış Notu</span>
                        <strong id="m_res_note" class="text-xs text-sky-300">Direkt Yol Verme</strong>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div class="bg-white rounded-3xl border border-slate-200 p-6 shadow-sm overflow-x-auto">
        <h2 class="text-lg font-black text-slate-950 mb-3">Hazır 3 Faz 400V Motor kW – Amper – Kablo Tablosu</h2>
        <table class="w-full text-left text-xs sm:text-sm">
            <thead>
                <tr class="border-b-2 border-slate-200 text-slate-600">
                    <th class="py-2 px-3">Motor Gücü</th>
                    <th class="py-2 px-3">Nominal Akım</th>
                    <th class="py-2 px-3">Şalter / Sigorta</th>
                    <th class="py-2 px-3">Kontaktör</th>
                    <th class="py-2 px-3">Bakır Kablo</th>
                </tr>
            </thead>
            <tbody>{table_rows}</tbody>
        </table>
    </div>

    <script>
    function calcMotor() {{
        const kw = parseFloat(document.getElementById('m_kw').value) || 0;
        const v = parseFloat(document.getElementById('m_volt').value) || 400;
        const cos = Math.min(1, Math.max(0.5, parseFloat(document.getElementById('m_cos').value) || 0.85));
        const eff = Math.min(1, Math.max(0.5, parseFloat(document.getElementById('m_eff').value) || 0.90));
        const mode = document.getElementById('m_start').value;
        const factor = v === 400 ? Math.sqrt(3) : 1;
        const amps = kw > 0 ? (kw * 1000) / (factor * v * cos * eff) : 0;

        const stdBreakers = [6, 10, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125, 160, 200, 250];
        const brk = stdBreakers.find(b => b >= amps * 1.25) || Math.ceil(amps * 1.25);

        const stdContactors = [9, 12, 18, 25, 32, 40, 50, 65, 80, 95, 115, 150, 185, 225];
        const contTarget = mode === 'yd' ? amps * 0.65 : amps * 1.1;
        const cont = stdContactors.find(c => c >= contTarget) || Math.ceil(contTarget);

        const cables = [[10,'1.5 mm²'],[16,'2.5 mm²'],[24,'4 mm²'],[31,'6 mm²'],[42,'10 mm²'],[56,'16 mm²'],[75,'25 mm²'],[95,'35 mm²'],[125,'50 mm²'],[160,'70 mm²']];
        const cab = (cables.find(c => c[0] >= amps * 1.15) || [999,'95 mm²'])[1];
        const prefix = v === 400 ? '4x' : '3x';

        document.getElementById('m_res_amp').textContent = amps.toFixed(1) + ' A';
        document.getElementById('m_res_brk').textContent = brk + ' A';
        document.getElementById('m_res_con').textContent = mode === 'vfd' ? kw + ' kW VFD' : (mode === 'yd' ? cont + ' A (Faz/Ana)' : cont + ' A');
        document.getElementById('m_res_cab').textContent = prefix + cab;
        document.getElementById('m_res_note').textContent = mode === 'yd' ? 'Faz akımı ~' + (amps / Math.sqrt(3)).toFixed(1) + ' A' : (mode === 'vfd' ? 'Ekranlı kablo önerilir' : 'Direkt DOL kalkış');
    }}
    calcMotor();
    </script>"""


def _cold_room_widget_html() -> str:
    return """
    <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Soğuk Oda Hacmi (m³)</label>
                    <input id="c_vol" type="number" step="1" min="5" value="120" oninput="calcCold()" class="w-full rounded-xl border border-slate-300 px-4 py-2.5 font-bold text-slate-900">
                </div>
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Hedef Sıcaklık</label>
                        <select id="c_temp" onchange="calcCold()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                            <option value="4">+4°C (Serin Muhafaza)</option>
                            <option value="0">0°C (Et / Süt)</option>
                            <option value="-18" selected>-18°C (Donuk Depo)</option>
                            <option value="-35">-35°C (Şoklama)</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Panel İzolasyonu</label>
                        <select id="c_ins" onchange="calcCold()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                            <option value="1.15">80 mm Panel</option>
                            <option value="1.0" selected>100 mm Panel</option>
                            <option value="0.88">120 mm Panel</option>
                            <option value="0.78">150 mm Panel</option>
                        </select>
                    </div>
                </div>
                <div>
                    <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Günlük Ürün Girişi (kg/gün)</label>
                    <input id="c_kg" type="number" step="100" min="0" value="1500" oninput="calcCold()" class="w-full rounded-xl border border-slate-300 px-4 py-2.5 font-bold text-slate-900">
                </div>
            </div>
            <div class="bg-[#001c30] text-white rounded-2xl p-6 flex flex-col justify-between space-y-4">
                <div>
                    <div class="text-xs font-bold uppercase tracking-wider text-sky-400 mb-1">Tahmini Toplam Soğutma Kapasitesi</div>
                    <div id="c_res_kw" class="text-4xl font-black text-amber-400">6.1 kW</div>
                    <div id="c_res_btu" class="text-xs text-slate-300 mt-1">~20.800 BTU/h • 5.250 kcal/h</div>
                </div>
                <div class="grid grid-cols-2 gap-3 text-xs">
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Tahmini Kompresör</span>
                        <strong id="c_res_hp" class="text-base text-white">~5.5 HP</strong>
                    </div>
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">PLC + Akıllı Defrost</span>
                        <strong class="text-base text-emerald-400">%20–28 Tasarruf</strong>
                    </div>
                </div>
                <p class="text-[11px] text-slate-400">* Ön fizibilite hesabıdır; kesin kompresör &amp; pano seçimi için ortam sıcaklığı ve ürün tipine göre ücretsiz keşif sunuyoruz.</p>
            </div>
        </div>
    </div>
    <script>
    function calcCold() {{
        const vol = parseFloat(document.getElementById('c_vol').value) || 0;
        const target = parseFloat(document.getElementById('c_temp').value);
        const ins = parseFloat(document.getElementById('c_ins').value) || 1.0;
        const kg = parseFloat(document.getElementById('c_kg').value) || 0;
        const deltaT = Math.max(5, 35 - target);
        const transmissionKw = Math.pow(vol, 2/3) * 6.0 * 0.25 * deltaT * ins / 1000.0;
        const productKw = (kg * 3.2 * deltaT) / (24 * 3600);
        const totalKw = (transmissionKw + productKw) * 1.25;
        const btu = Math.round(totalKw * 3412.14);
        const kcal = Math.round(totalKw * 859.84);
        const hp = Math.max(1, (totalKw / 1.15)).toFixed(1);
        document.getElementById('c_res_kw').textContent = totalKw.toFixed(1) + ' kW';
        document.getElementById('c_res_btu').textContent = '~' + btu.toLocaleString('tr-TR') + ' BTU/h • ' + kcal.toLocaleString('tr-TR') + ' kcal/h';
        document.getElementById('c_res_hp').textContent = '~' + hp + ' HP';
    }}
    calcCold();
    </script>"""


def _comp_widget_html() -> str:
    return """
    <div class="bg-white rounded-3xl border border-slate-200 p-6 sm:p-8 shadow-sm">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="space-y-4">
                <div>
                    <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Tesis Aktif Gücü (kW)</label>
                    <input id="k_kw" type="number" step="5" min="5" value="100" oninput="calcComp()" class="w-full rounded-xl border border-slate-300 px-4 py-2.5 font-bold text-slate-900">
                </div>
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Mevcut cos φ</label>
                        <input id="k_c1" type="number" step="0.01" min="0.4" max="0.99" value="0.78" oninput="calcComp()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                    </div>
                    <div>
                        <label class="block text-xs font-extrabold uppercase text-slate-600 mb-1.5">Hedef cos φ</label>
                        <input id="k_c2" type="number" step="0.01" min="0.85" max="1" value="0.98" oninput="calcComp()" class="w-full rounded-xl border border-slate-300 px-3 py-2.5 font-bold text-slate-900">
                    </div>
                </div>
            </div>
            <div class="bg-[#001c30] text-white rounded-2xl p-6 flex flex-col justify-between space-y-4">
                <div>
                    <div class="text-xs font-bold uppercase tracking-wider text-sky-400 mb-1">Gereken Kondansatör Gücü</div>
                    <div id="k_res_kvar" class="text-4xl font-black text-amber-400">59.9 kVAr</div>
                </div>
                <div class="grid grid-cols-2 gap-3 text-xs">
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Endüktif Ceza Riski</span>
                        <strong id="k_res_risk" class="text-base text-rose-400">YÜKSEK (%80 > %20)</strong>
                    </div>
                    <div class="bg-white/10 rounded-xl p-3">
                        <span class="text-slate-300 block">Önerilen Pano Tipi</span>
                        <strong id="k_res_type" class="text-xs text-emerald-300">Harmonik Filtreli + SVC</strong>
                    </div>
                </div>
                <p class="text-[11px] text-slate-400">EPDK sınırları: Endüktif %20 (cos φ ≥ 0.981) ve Kapasitif %15 aşıldığında faturaya reaktif güç cezası yansır.</p>
            </div>
        </div>
    </div>
    <script>
    function calcComp() {{
        const kw = parseFloat(document.getElementById('k_kw').value) || 0;
        const c1 = Math.min(0.99, Math.max(0.4, parseFloat(document.getElementById('k_c1').value) || 0.78));
        const c2 = Math.min(1.0, Math.max(c1, parseFloat(document.getElementById('k_c2').value) || 0.98));
        const tan1 = Math.tan(Math.acos(c1));
        const tan2 = Math.tan(Math.acos(c2));
        const kvar = Math.max(0, kw * (tan1 - tan2));
        const indRatio = Math.round(tan1 * 100);
        document.getElementById('k_res_kvar').textContent = kvar.toFixed(1) + ' kVAr';
        const riskEl = document.getElementById('k_res_risk');
        if (indRatio > 20) {{
            riskEl.textContent = 'CEZA RİSKİ (%' + indRatio + ' > %20)';
            riskEl.className = 'text-sm font-black text-rose-400';
        }} else {{
            riskEl.textContent = 'GÜVENLİ (%' + indRatio + ' ≤ %20)';
            riskEl.className = 'text-sm font-black text-emerald-400';
        }}
    }}
    calcComp();
    </script>"""


def generate_tool_page(
    tool: Dict[str, object],
    site_url: str,
    main_website: str,
    whatsapp_phone: str,
    phone_display: str,
    header_html: str,
    footer_html: str,
) -> str:
    """Build an individual /arac/<slug>/ calculator page."""
    slug = str(tool["slug"])
    title = str(tool["title"])
    h1 = str(tool["h1"])
    desc = str(tool["meta_desc"])
    canonical = f"{site_url}/arac/{slug}/"

    if slug == "motor-akimi-ve-sigorta-hesaplama":
        widget = _motor_widget_html()
    elif slug == "soguk-oda-kapasite-hesaplama":
        widget = _cold_room_widget_html()
    else:
        widget = _comp_widget_html()

    faq_items = tool["faq"]
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "name": h1,
            "description": desc,
            "url": canonical,
            "applicationCategory": "EngineeringApplication",
            "operatingSystem": "Web",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"},
            "publisher": {
                "@type": "Organization",
                "name": "GKM Elektrik & Mühendislik",
                "url": site_url,
                "sameAs": [main_website],
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq_items  # type: ignore[misc]
            ],
        },
    ]

    pillars_html = "".join(
        f"""<a href="{site_url}{purl}" class="flex items-center justify-between bg-slate-50 hover:bg-sky-50 border border-slate-200 hover:border-sky-400 rounded-xl px-4 py-3 text-sm font-bold text-slate-800 transition">
            <span>{html.escape(ptitle)}</span>
            <span class="text-sky-600">➔</span>
        </a>"""
        for ptitle, purl in tool["pillars"]  # type: ignore[misc]
    )

    faq_html = "".join(
        f"""<div class="bg-white rounded-2xl border border-slate-200 p-5">
            <h3 class="font-bold text-slate-900 text-sm mb-1.5">{html.escape(q)}</h3>
            <p class="text-xs sm:text-sm text-slate-600 leading-relaxed">{html.escape(a)}</p>
        </div>"""
        for q, a in faq_items  # type: ignore[misc]
    )

    other_tools = "".join(
        f'<a href="{site_url}/arac/{t["slug"]}/" class="text-xs font-bold px-3 py-2 rounded-xl bg-slate-100 hover:bg-amber-100 text-slate-800 transition">{html.escape(str(t["h1"]))} ➔</a>'
        for t in TOOLS
        if t["slug"] != slug
    )

    wa_link = f"https://wa.me/{whatsapp_phone}?text={urllib.parse.quote('Merhaba GKM Elektrik, hesaplama sonucuna göre pano / otomasyon teklifi almak istiyoruz.')}"

    head = _render_tool_head(site_url, title, desc, canonical, json.dumps(schema, ensure_ascii=False))
    return f"""{head}
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen flex flex-col justify-between">
    {header_html}
    <main class="flex-1">
        <section class="bg-[#001c30] text-white py-10 px-4 sm:px-6 border-b border-sky-900/50">
            <div class="max-w-5xl mx-auto">
                <div class="text-xs font-bold text-amber-400 uppercase tracking-wider mb-2">📐 Ücretsiz Mühendislik Aracı (0 TL)</div>
                <h1 class="text-2xl sm:text-4xl font-black tracking-tight mb-3">{html.escape(h1)}</h1>
                <p class="text-slate-300 text-sm sm:text-base max-w-3xl leading-relaxed">{html.escape(str(tool['lead']))}</p>
            </div>
        </section>

        <section class="max-w-5xl mx-auto px-4 sm:px-6 py-8 space-y-8">
            {widget}

            <div class="bg-sky-50 border border-sky-200 rounded-2xl p-6 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
                <div>
                    <h2 class="text-base sm:text-lg font-black text-slate-950">Hesabınıza Uygun Hazır Pano veya Otomasyon Teklifi İster misiniz?</h2>
                    <p class="text-xs sm:text-sm text-slate-600 mt-1">Sakarya, Kocaeli, Düzce ve tüm Türkiye için EPLAN projeli, faturalı imalat.</p>
                </div>
                <div class="flex flex-wrap gap-2 shrink-0">
                    <a href="tel:{whatsapp_phone}" class="bg-sky-600 hover:bg-sky-500 text-white font-bold text-xs sm:text-sm px-4 py-2.5 rounded-xl transition">📞 {phone_display}</a>
                    <a href="{wa_link}" target="_blank" rel="noopener" class="bg-[#25D366] hover:bg-[#20ba5c] text-white font-black text-xs sm:text-sm px-4 py-2.5 rounded-xl transition">💬 WhatsApp Teklif Al</a>
                </div>
            </div>

            <div class="bg-white rounded-3xl border border-slate-200 p-6 shadow-sm space-y-4">
                <h2 class="text-lg font-black text-slate-950">İlgili Mühendislik Rehberleri</h2>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    {pillars_html}
                    <a href="{site_url}/hizmet-bolgeleri/" class="flex items-center justify-between bg-slate-50 hover:bg-sky-50 border border-slate-200 rounded-xl px-4 py-3 text-sm font-bold text-slate-800 transition">
                        <span>📍 Hizmet Bölgelerimiz (14 OSB)</span>
                        <span class="text-sky-600">➔</span>
                    </a>
                </div>
                <div class="pt-3 border-t border-slate-100 flex flex-wrap gap-2">
                    {other_tools}
                    <a href="{site_url}/hesaplama/" class="text-xs font-bold px-3 py-2 rounded-xl bg-amber-500 text-slate-950">Tüm Hesaplayıcılar ➔</a>
                </div>
            </div>

            <div class="space-y-3">
                <h2 class="text-lg font-black text-slate-950">Sık Sorulan Sorular</h2>
                <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {faq_html}
                </div>
            </div>
        </section>
    </main>
    {footer_html}
</body>
</html>"""
