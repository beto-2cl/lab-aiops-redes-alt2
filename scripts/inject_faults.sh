#!/usr/bin/env bash
set -euo pipefail
ACTION="${1:-loss}"
NODE="${2:-h1}"
IFACE="${3:-eth1}"
VALUE="${4:-25%}"

if [ "${ACTION}" = "clear" ]; then
  echo "[fault] Limpiando fallos en net-exporter y Containerlab..."
  docker exec noc-net-exporter rm -f /tmp/inject_fault.flag 2>/dev/null || true
  docker exec "clab-aiops-netlab-${NODE}" tc qdisc del dev "${IFACE}" root 2>/dev/null || true
  echo "[fault] Fallos limpiados."
else
  echo "[fault] Inyectando pérdida/latencia (${VALUE}) en ${NODE}:${IFACE} y activando alerta en net-exporter..."
  docker exec noc-net-exporter touch /tmp/inject_fault.flag 2>/dev/null || true
  docker exec "clab-aiops-netlab-${NODE}" tc qdisc replace dev "${IFACE}" root netem loss "${VALUE}" delay 120ms 2>/dev/null || true
  echo "[fault] Fallo inyectado. Verifica Prometheus (9090), Alertmanager (9093) y Portal ITSM (8080)."
fi
