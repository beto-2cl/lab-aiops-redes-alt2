#!/usr/bin/env python3
import os
import json
import urllib.request
from datetime import datetime

OUT_DIR = "telemetry_exports"
os.makedirs(OUT_DIR, exist_ok=True)
ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

def fetch_json(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception as e:
        return {"error": str(e), "url": url}

prom_rtt = fetch_json("http://localhost:9090/api/v1/query?query=net_link_rtt_ms")
prom_loss = fetch_json("http://localhost:9090/api/v1/query?query=net_link_packet_loss_pct")
alerts = fetch_json("http://localhost:9093/api/v2/alerts")

bundle = {
    "exported_at": ts,
    "prometheus_rtt": prom_rtt,
    "prometheus_loss": prom_loss,
    "alertmanager_alerts": alerts,
}
out_file = os.path.join(OUT_DIR, f"noc_telemetry_{ts}.json")
with open(out_file, "w", encoding="utf-8") as f:
    json.dump(bundle, f, indent=2)
print(f"[export] Telemetría NOC guardada en {out_file}")
