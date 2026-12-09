# Streamlit tabanlı canlı simülasyon ve kontrol ekranı

import sys
import os
import time
import streamlit as st
import matplotlib.pyplot as plt

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.sensor_simulator import generate_scenario_data
from src.fusion_engine import compute_adaptive_fusion
from src.mesh_packet import build_lora_mesh_packet

st.set_page_config(page_title="Canlıİz - Adaptif Sensör Füzyonu", layout="wide")

st.title("Canlıİz: Adaptif Sensör Güvenilirliği Tabanlı Enkaz Altı Canlı Tespit Sistemi")
st.caption("LWIR Termal + 60 GHz mmWave Mikro-Hareket Radarı + NDIR CO₂ Üç Modlu Karar Destek Paneli")

scenario = st.sidebar.selectbox(
    "Enkaz Test Senaryosu Seçin:",
    [
        "1. Gerçek Kazazede (Yüzeysel Boşluk)",
        "2. Yanlış Alarm Testi (Sıcak Su Borusu)",
        "3. Kalın Beton Arkası (Termal Engelli)",
        "4. Mekanik Titreşim & Rüzgârlı Açık Alan",
    ],
)

start_time = time.perf_counter()
thermal_map, t_radar, radar_sig, t_co2, co2_series, env_meta = generate_scenario_data(scenario)
res = compute_adaptive_fusion(thermal_map, radar_sig, co2_series, env_meta)
latency_ms = round((time.perf_counter() - start_time) * 1000, 2)

# Üst KPI Kartları
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Canlılık Olasılığı", f"%{res['fusion_score']}")
c2.metric("Solunum Hızı", f"{res['est_resp_bpm']} / dk")
c3.metric("Kalp Atışı", f"{res['est_heart_bpm']} bpm")
c4.metric("CO₂ Artışı", f"+{res['co2_delta']} ppm")
c5.metric("İşlem Gecikmesi", f"{latency_ms} ms")

if res["fusion_score"] >= 70.0:
    st.success(f"KARAR: YÜKSEK OLASILIKLI CANLI TESPİTİ (%{res['fusion_score']}) — Kurtarma ekibi yönlendirilebilir.")
elif res["fusion_score"] >= 40.0:
    st.warning(f"KARAR: ŞÜPHELİ SİNYAL (%{res['fusion_score']}) — Farklı açıdan ikincil tarama önerilir.")
else:
    st.error(f"KARAR: CANSIZ KAYNAK / YANLIŞ ALARM ELENDİ (%{res['fusion_score']}) — Müdahale önceliği düşük.")

st.subheader("Adaptif Sensör Güvenilirlik Ağırlıkları (Çevresel Koşul Telafisi)")
w1, w2, w3 = st.columns(3)
w1.info(f"**Termal Güven Ağırlığı:** %{int(res['weights']['Termal']*100)} (Ham Skor: %{res['p_thermal']})")
w2.info(f"**mmWave Radar Ağırlığı:** %{int(res['weights']['Radar']*100)} (Ham Skor: %{res['p_radar']} | SNR: {res['snr']})")
w3.info(f"**NDIR CO₂ Ağırlığı:** %{int(res['weights']['CO2']*100)} (Ham Skor: %{res['p_co2']})")

g1, g2, g3 = st.columns(3)
with g1:
    st.markdown("**1. LWIR Termal Matris (32x24)**")
    fig1, ax1 = plt.subplots(figsize=(4, 3))
    im = ax1.imshow(thermal_map, cmap="inferno", vmin=20, vmax=38)
    plt.colorbar(im, ax=ax1, label="°C")
    st.pyplot(fig1)

with g2:
    st.markdown("**2. mmWave Radar FFT Spektrumu**")
    fig2, ax2 = plt.subplots(figsize=(4, 3))
    ax2.plot(res["freqs"], res["fft_mag"], color="#2563eb")
    ax2.axvspan(0.1, 0.5, color="green", alpha=0.15, label="Solunum (0.1-0.5 Hz)")
    ax2.axvspan(0.8, 2.5, color="red", alpha=0.15, label="Nabız (0.8-2.5 Hz)")
    ax2.set_xlim(0, 3.5)
    ax2.set_xlabel("Frekans (Hz)")
    ax2.legend(fontsize=7)
    st.pyplot(fig2)

with g3:
    st.markdown("**3. NDIR CO₂ Konsantrasyon Trendi**")
    fig3, ax3 = plt.subplots(figsize=(4, 3))
    ax3.plot(t_co2, co2_series, marker="o", color="#059669")
    ax3.set_xlabel("Zaman (sn)")
    ax3.set_ylabel("CO₂ (ppm)")
    st.pyplot(fig3)

with st.expander("LoRa / Mesh Ağ Veri Paketi Önizlemesi (Baz İstasyonu Kesintisi Modu)"):
    packet = build_lora_mesh_packet("NODE-KBU-01", 41.2061, 32.6204, res)
    st.json(packet)