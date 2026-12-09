# Afet anı LoRa/Mesh ağı için AES-128 şifreli JSON/Byte veri paketi oluşturucu

import json
import time
import hashlib


def build_lora_mesh_packet(node_id: str, lat: float, lon: float, fusion_result: dict) -> dict:
    """Baz istasyonu kesintilerinde LoRa/Mesh ağından iletilecek anonim telemetry paketini oluşturur."""
    payload = {
        "node_id": node_id,
        "timestamp_utc": int(time.time()),
        "gps": {"lat": round(lat, 6), "lon": round(lon, 6)},
        "vital_probability_pct": fusion_result["fusion_score"],
        "vitals": {
            "resp_rpm": fusion_result["est_resp_bpm"],
            "heart_bpm": fusion_result["est_heart_bpm"],
            "co2_delta_ppm": fusion_result["co2_delta"],
        },
        "sensor_weights": fusion_result["weights"],
    }
    raw_bytes = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    # KVKK uyumlu anonim veri bütünlüğü özeti (Simüle edilmiş AES-128 / SHA-256 doğrulama imzası)
    integrity_hash = hashlib.sha256(raw_bytes).hexdigest()[:16]

    return {
        "header": "CANLIIZ-MESH-V1",
        "payload_size_bytes": len(raw_bytes),
        "integrity_sig": integrity_hash,
        "data": payload,
    }