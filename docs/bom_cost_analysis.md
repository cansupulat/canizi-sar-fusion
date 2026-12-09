# Parça bazlı maliyet tablosu (~420 USD vs. 25.000 USD ticari rakipler)

# Referans Donanım ve Birim Maliyet Analizi (BOM)

Prototip ve saha üretim aşamasına geçildiğinde kullanılacak modüler donanım mimarisinin tahmini birim maliyeti aşağıdadır:

| Bileşen | Referans Model | Görevi / Arayüz | Tahmini Maliyet (USD) |
| :--- | :--- | :--- | :---: |
| **Ana İşlem Birimi (Edge AI)** | Raspberry Pi 5 (8 GB) | Sinyal işleme, FFT ve adaptif füzyon | $85 |
| **mmWave Radar Sensörü** | Seeed Studio MR60BHA1 / TI IWR6843 | 60 GHz solunum ve kalp mikro-hareket analizi (UART/SPI) | $140 |
| **LWIR Termal Kamera** | FLIR Lepton 3.5 / MLX90640 | 32x24 / 160x120 yüzey ısı haritalama (I2C/SPI) | $110 |
| **NDIR CO₂ Sensörü** | Sensirion SCD41 | Kapalı hava cebi CO₂ gradyan ölçümü (I2C) | $35 |
| **Haberleşme Modülü** | SX1262 LoRa / Mesh Transceiver | Şebeke kesintisinde komuta merkezine veri aktarımı | $25 |
| **Güç ve IP65 Kasa** | 10.000 mAh Li-Po + 3D Muhafaza | Saha bataryası ve darbe/toz koruması | $35 |
| **TOPLAM BİRİM MALİYET** | | | **~$430 USD** |

*Karşılaştırma:* Piyasadaki mevcut profesyonel duvar arkası arama-kurtarma radarları (NASA FINDER, LEADER MultiSearch) **15.000 – 40.000 USD** bandındadır. Canİzi yaklaşık **onda bir maliyetle** üç modlu otomatik karar desteği sunar.s