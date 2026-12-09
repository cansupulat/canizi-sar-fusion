# Canİzi: Adaptif Sensör Güvenilirliği Tabanlı Üç Modlu Enkaz Altı Canlı Tespit Sistemi

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Yarışma](https://img.shields.io/badge/Turkcell-Yarının%20Teknoloji%20Liderleri-003399.svg)](#)

**Canİzi**, afet sonrası enkaz altı arama-kurtarma operasyonlarında sıcak su boruları, yeni sönmüş cihazlar veya güneşten ısınmış metal yüzeyler nedeniyle oluşan yüksek **yanlış pozitif (false positive)** alarm oranlarını düşürmek amacıyla geliştirilmiş, **adaptif sensör güvenilirliği** odaklı üç modlu bir karar destek ve simülasyon sistemidir.

---

## Çözülen Problem ve Temel Yaklaşım

Mevcut sahada kullanılan tekil kızılötesi termal kameralar yalnızca yüzey sıcaklığını ölçtüğü için cansız ısı kaynaklarını insan vücut ısısıyla (35–37 °C) karıştırabilmektedir. Öte yandan yüksek hassasiyetli duvar arkası radar sistemleri (15.000–40.000 USD) yüksek maliyetleri nedeniyle yerel ekiplere yaygınlaştırılamamakta ve çoğu zaman otomatik karar üretmek yerine operatör yorumuna dayanmaktadır.

**Canİzi**, üç farklı fiziksel prensibi tek bir karar motorunda birleştirerek her sensörün kör noktasını diğeriyle kapatır:

1. **LWIR Termal Görüntüleme (8–16 Hz):** Bölgesel ısı dağılımını ve geometrik kompaktlığı (insan formu vs. ince uzun sıcak boru hattı) analiz eder.
2. **60 GHz mmWave / UWB Mikro-Hareket Radarı (20 Hz):** Göğüs kafesindeki milimetrik solunum genleşmelerini (0.1–0.5 Hz) ve kardiyak ballistokardiyografik mikro-titreşimleri (0.8–2.5 Hz) FFT spektral analiziyle ayrıştırır.
3. **NDIR CO₂ Gaz Sensörü (1 Hz):** Kalın beton arkasındaki kapalı hava ceplerinde kazazede solunumuna bağlı yükselen karbondioksit konsantrasyon gradyanını (ppm/sn) doğrular.

### Özgün Değer: Dinamik Sensör Güvenilirliği (`W_termal`, `W_radar`, `W_CO2`)
Enkaz ortamında her sensör her koşulda eşit doğrulukta çalışmaz. Sistemimiz çevresel gürültü ve sinyal-gürültü oranına (SNR) göre sensör ağırlıklarını gerçek zamanlı günceller:
* **Kalın Beton Arkası:** Termal kameranın görüşü engellendiğinde `W_termal` otomatik düşürülür; radar mikro-hareketleri ve kapalı cepteki CO₂ gradyanına öncelik verilir.
* **Mekanik Titreşim & Rüzgârlı Açık Alan:** Enkaz sallantısında radar ağırlığı (`W_radar`), hava akımı algılandığında ise dağılan gaz nedeniyle CO₂ ağırlığı (`W_CO2`) dinamik olarak azaltılır.

---

## Sistem Mimarisi ve Veri Akışı

```text
[LWIR Termal (8-16Hz)] ──► Bilinear İnterpolasyon & Geometrik Analiz ──┐
[60GHz mmWave (20Hz)]  ──► Clutter Removal & Band-Pass FFT (SNR)     ──┼──► Adaptif Füzyon Motoru ──► Canlılık Skoru (%)
[NDIR CO2 (1Hz)]       ──► Taban Seviyesi Ayrıştırma & Gradyan       ──┘      (Dempster-Shafer /          & LoRa/Mesh
                                                                             Ağırlıklı Bayesian)         AES-128 Paket
