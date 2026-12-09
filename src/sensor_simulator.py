# 4 farklı enkaz senaryosu için termal, radar ve CO2 veri üreticisi

import numpy as np


def generate_scenario_data(scenario: str, duration: int = 10, fs_radar: int = 20):
    """4 farklı enkaz senaryosu için zaman damgalı sentetik sensör verileri üretir."""
    t_radar = np.linspace(0, duration, duration * fs_radar, endpoint=False)
    t_co2 = np.arange(0, duration + 1)
    thermal_map = np.random.normal(21.0, 0.4, (24, 32))

    if scenario == "1. Gerçek Kazazede (Yüzeysel Boşluk)":
        y, x = np.ogrid[:24, :32]
        mask = (x - 16) ** 2 + (y - 12) ** 2 <= 18
        thermal_map[mask] = np.random.normal(36.2, 0.3, mask.sum())

        resp = 0.80 * np.sin(2 * np.pi * 0.30 * t_radar)   # 18 solunum/dk
        heart = 0.25 * np.sin(2 * np.pi * 1.80 * t_radar)  # 108 bpm
        radar_sig = resp + heart + np.random.normal(0, 0.15, len(t_radar))

        co2_series = 420 + 140 * t_co2 + np.random.normal(0, 15, len(t_co2))
        env_meta = {"airflow": "low", "wall_attenuation": "low", "vibration": "low"}

    elif scenario == "2. Yanlış Alarm Testi (Sıcak Su Borusu)":
        thermal_map[11:13, 3:29] = np.random.normal(36.5, 0.2, (2, 26))
        radar_sig = np.random.normal(0, 0.20, len(t_radar))
        co2_series = 415 + np.random.normal(0, 8, len(t_co2))
        env_meta = {"airflow": "low", "wall_attenuation": "low", "vibration": "low"}

    elif scenario == "3. Kalın Beton Arkası (Termal Engelli)":
        thermal_map = np.random.normal(22.0, 0.3, (24, 32))

        resp = 0.55 * np.sin(2 * np.pi * 0.25 * t_radar)   # 15 solunum/dk
        heart = 0.18 * np.sin(2 * np.pi * 1.50 * t_radar)  # 90 bpm
        radar_sig = resp + heart + np.random.normal(0, 0.18, len(t_radar))

        co2_series = 430 + 100 * t_co2 + np.random.normal(0, 18, len(t_co2))
        env_meta = {"airflow": "low", "wall_attenuation": "high", "vibration": "low"}

    else:  # "4. Mekanik Titreşim & Rüzgârlı Açık Alan"
        y, x = np.ogrid[:24, :32]
        mask = (x - 14) ** 2 + (y - 10) ** 2 <= 16
        thermal_map[mask] = np.random.normal(35.6, 0.4, mask.sum())

        resp = 0.60 * np.sin(2 * np.pi * 0.28 * t_radar)
        radar_sig = resp + np.random.normal(0, 0.75, len(t_radar))

        co2_series = 420 + 8 * t_co2 + np.random.normal(0, 35, len(t_co2))
        env_meta = {"airflow": "high", "wall_attenuation": "low", "vibration": "high"}

    return thermal_map, t_radar, radar_sig, t_co2, co2_series, env_meta