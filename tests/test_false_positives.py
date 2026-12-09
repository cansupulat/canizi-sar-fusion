# Tekil termal vs. 3 modlu füzyon yanlış alarm karşılaştırma testi

import sys
import os
import time
import numpy as np

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.sensor_simulator import generate_scenario_data
from src.fusion_engine import compute_adaptive_fusion


def run_benchmark(n_trials: int = 100):
    np.random.seed(42)
    thermal_only_fp = 0
    fusion_fp = 0
    latencies = []

    for _ in range(n_trials):
        t0 = time.perf_counter()
        thermal_map, _, radar_sig, _, co2_series, env_meta = generate_scenario_data(
            "2. Yanlış Alarm Testi (Sıcak Su Borusu)"
        )
        res = compute_adaptive_fusion(thermal_map, radar_sig, co2_series, env_meta)
        latencies.append((time.perf_counter() - t0) * 1000)

        # Sadece 35°C üstü piksel sayısına bakan klasik termal kamera
        if np.sum(thermal_map >= 35.0) > 20:
            thermal_only_fp += 1
        # Canİzi üç modlu adaptif füzyon kararı
        if res["fusion_score"] >= 70.0:
            fusion_fp += 1

    print(f"Toplam Deneme (Sıcak Boru Senaryosu): {n_trials}")
    print(f"Tekil Termal Kamera Yanlış Alarm Sayısı : {thermal_only_fp}/{n_trials} (%{thermal_only_fp})")
    print(f"Canİzi Üç Modlu Füzyon Yanlış Alarm   : {fusion_fp}/{n_trials} (%{fusion_fp})")
    print(f"Ortalama İşlem Gecikmesi               : {np.mean(latencies):.2f} ms")


if __name__ == "__main__":
    run_benchmark()