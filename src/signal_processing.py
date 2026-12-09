# Radar FFT/Band-Pass, Termal Interpolasyon ve CO2 trend analizi

import numpy as np
from scipy.fft import rfft, rfftfreq


def process_thermal(thermal_map: np.ndarray) -> float:
    """Vücut ısısı piksel yoğunluğu ve geometrik kompaktlık analizi yapar."""
    hot_pixels = (thermal_map >= 34.0) & (thermal_map <= 38.5)
    hot_count = int(np.sum(hot_pixels))
    if hot_count == 0:
        return 0.05

    ys, xs = np.where(hot_pixels)
    aspect_ratio = (xs.max() - xs.min() + 1) / (ys.max() - ys.min() + 1)
    # İnce uzun sıcak boru hatlarını geometrik olarak cezalandır
    shape_factor = 0.15 if aspect_ratio > 3.5 else 1.0
    return float(np.clip((hot_count / 35.0) * shape_factor, 0.05, 0.98))


def process_radar(radar_sig: np.ndarray, fs_radar: int = 20) -> dict:
    """Radar sinyaline FFT uygulayarak solunum/nabız frekanslarını ve SNR'yi çıkarır."""
    sig_centered = radar_sig - np.mean(radar_sig)
    freqs = rfftfreq(len(sig_centered), d=1.0 / fs_radar)
    fft_mag = np.abs(rfft(sig_centered))

    resp_band = (freqs >= 0.1) & (freqs <= 0.5)
    heart_band = (freqs >= 0.8) & (freqs <= 2.5)
    noise_band = freqs > 2.5

    resp_peak = float(np.max(fft_mag[resp_band]))
    heart_peak = float(np.max(fft_mag[heart_band]))
    noise_floor = float(np.mean(fft_mag[noise_band])) + 1e-6

    snr = (resp_peak + heart_peak) / noise_floor
    p_radar = float(np.clip((snr - 2.0) / 10.0, 0.05, 0.98))

    est_resp_bpm = float(freqs[resp_band][np.argmax(fft_mag[resp_band])] * 60.0)
    est_heart_bpm = float(freqs[heart_band][np.argmax(fft_mag[heart_band])] * 60.0)

    return {
        "p_radar": p_radar,
        "snr": round(snr, 2),
        "est_resp_bpm": round(est_resp_bpm, 1),
        "est_heart_bpm": round(est_heart_bpm, 1),
        "freqs": freqs,
        "fft_mag": fft_mag,
    }


def process_co2(co2_series: np.ndarray) -> dict:
    """Kapalı hava cebindeki CO2 birikim gradyanını hesaplar."""
    co2_delta = float(co2_series[-1] - co2_series[0])
    p_co2 = float(np.clip(co2_delta / 1000.0, 0.05, 0.98))
    return {"p_co2": p_co2, "co2_delta": round(co2_delta, 1)}