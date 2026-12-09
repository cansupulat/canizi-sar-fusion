# Dinamik SNR güvenilirlik ağırlıklandırması ve Bayesian/Dempster-Shafer füzyonu

from src.signal_processing import process_thermal, process_radar, process_co2


def compute_adaptive_fusion(thermal_map, radar_sig, co2_series, env_meta, fs_radar: int = 20) -> dict:
    """Çevresel koşullara göre sensör güven ağırlıklarını günceller ve nihai olasılığı hesaplar."""
    p_thermal = process_thermal(thermal_map)
    radar_res = process_radar(radar_sig, fs_radar=fs_radar)
    co2_res = process_co2(co2_series)

    # Dinamik Sensör Güvenilirlik Ağırlıkları (W_thermal, W_radar, W_co2)
    w_thermal = 0.15 if env_meta.get("wall_attenuation") == "high" else 1.0
    w_radar = 0.35 if env_meta.get("vibration") == "high" else 1.0
    w_co2 = 0.25 if env_meta.get("airflow") == "high" else 1.0

    total_w = w_thermal + w_radar + w_co2
    norm_weights = {
        "Termal": round(w_thermal / total_w, 2),
        "Radar": round(w_radar / total_w, 2),
        "CO2": round(w_co2 / total_w, 2),
    }

    fusion_score = (
        w_thermal * p_thermal
        + w_radar * radar_res["p_radar"]
        + w_co2 * co2_res["p_co2"]
    ) / total_w * 100.0

    return {
        "p_thermal": round(p_thermal * 100, 1),
        "p_radar": round(radar_res["p_radar"] * 100, 1),
        "p_co2": round(co2_res["p_co2"] * 100, 1),
        "weights": norm_weights,
        "fusion_score": round(fusion_score, 1),
        "snr": radar_res["snr"],
        "est_resp_bpm": radar_res["est_resp_bpm"],
        "est_heart_bpm": radar_res["est_heart_bpm"],
        "co2_delta": co2_res["co2_delta"],
        "freqs": radar_res["freqs"],
        "fft_mag": radar_res["fft_mag"],
    }