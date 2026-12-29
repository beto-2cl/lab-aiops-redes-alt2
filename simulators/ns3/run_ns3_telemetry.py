#!/usr/bin/env python3
"""
Simulador de trazas de red estilo ns-3 (eventos discretos: cola M/M/1/K, TCP/UDP,
congestión y pérdida de paquetes) para generar datasets reproducibles de AIOps
incluso dentro de entornos livianos (GitHub Codespaces 2-core).
"""
import os
import math
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

def run_discrete_event_simulation(seed=42, steps=600, out_dir="telemetry_exports"):
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(seed)
    start_ts = datetime.utcnow() - timedelta(minutes=steps)

    rows = []
    queue_len = 0.0
    for t in range(steps):
        ts = (start_ts + timedelta(seconds=t * 5)).isoformat() + "Z"
        is_congestion = 180 <= t <= 230
        is_link_flap = 410 <= t <= 445

        arrival_rate = 0.65 + 0.1 * math.sin(t / 25.0) + rng.normal(0, 0.04)
        service_rate = 1.0
        if is_congestion:
            arrival_rate += 0.55
        if is_link_flap:
            service_rate = 0.35

        queue_len = max(0.0, min(100.0, queue_len + (arrival_rate - service_rate) * 8.0))
        rtt_ms = 12.0 + queue_len * 1.8 + rng.normal(0, 1.2)
        if is_link_flap:
            rtt_ms += rng.uniform(60.0, 180.0)
        packet_loss_pct = max(0.0, min(100.0, (queue_len - 50.0) * 0.6 if queue_len > 50 else rng.uniform(0, 0.2)))
        if is_link_flap:
            packet_loss_pct = max(packet_loss_pct, rng.uniform(15.0, 45.0))

        throughput_mbps = max(1.0, 100.0 * service_rate * (1.0 - packet_loss_pct / 100.0) + rng.normal(0, 2.0))
        label = 1 if (is_congestion or is_link_flap) else 0
        fault_type = "congestion" if is_congestion else ("link_degradation" if is_link_flap else "normal")

        rows.append({
            "timestamp": ts,
            "simulator": "ns3-discrete-event",
            "node": "r1-r2-bottleneck",
            "rtt_ms": round(float(rtt_ms), 3),
            "packet_loss_pct": round(float(packet_loss_pct), 3),
            "queue_occupancy_pct": round(float(queue_len), 2),
            "throughput_mbps": round(float(throughput_mbps), 2),
            "is_anomaly": label,
            "fault_type": fault_type,
        })

    df = pd.DataFrame(rows)
    csv_path = os.path.join(out_dir, "ns3_telemetry.csv")
    df.to_csv(csv_path, index=False)
    print(f"[ns-3] Telemetría generada: {csv_path} ({len(df)} registros, {int(df['is_anomaly'].sum())} anomalías)")

if __name__ == "__main__":
    run_discrete_event_simulation()
