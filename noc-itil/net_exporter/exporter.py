import os
import time
import math
import random
from prometheus_client import start_http_server, Gauge

rtt_gauge = Gauge("net_link_rtt_ms", "Latencia RTT del enlace en ms", ["link", "layer"])
loss_gauge = Gauge("net_link_packet_loss_pct", "Pérdida de paquetes en porcentaje", ["link", "layer"])
util_gauge = Gauge("net_link_utilization_pct", "Utilización de ancho de banda", ["link", "layer"])

LINKS = [("r1-r2", "L3-OSPF"), ("r1-r3", "L3-OSPF"), ("r2-r3", "L3-OSPF"), ("gnb-ue1", "L1-RF-Sionna")]

def main():
    start_http_server(9105)
    t = 0
    while True:
        fault_active = os.path.exists("/tmp/inject_fault.flag")
        for link, layer in LINKS:
            base_rtt = 14.0 + 3.0 * math.sin(t / 10.0) + random.uniform(-1.0, 1.5)
            base_loss = max(0.0, random.uniform(0.0, 0.3))
            base_util = 35.0 + 15.0 * math.sin(t / 15.0) + random.uniform(-3.0, 3.0)

            if fault_active and link in ("r1-r2", "gnb-ue1"):
                base_rtt += random.uniform(95.0, 160.0)
                base_loss = random.uniform(12.0, 30.0)
                base_util = min(99.0, base_util + 45.0)

            rtt_gauge.labels(link=link, layer=layer).set(round(base_rtt, 2))
            loss_gauge.labels(link=link, layer=layer).set(round(base_loss, 2))
            util_gauge.labels(link=link, layer=layer).set(round(base_util, 2))
        t += 1
        time.sleep(5)

if __name__ == "__main__":
    main()
