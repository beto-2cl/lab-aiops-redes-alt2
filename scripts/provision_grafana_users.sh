#!/usr/bin/env bash
set -euo pipefail

GRAFANA_URL="${GRAFANA_URL:-http://localhost:3000}"
ADMIN_AUTH="admin:admin_aiops"

echo "[grafana] Esperando a que Grafana esté disponible en ${GRAFANA_URL}..."
for _ in $(seq 1 30); do
  if curl -sf "${GRAFANA_URL}/api/health" >/dev/null; then
    break
  fi
  sleep 2
done

for i in $(seq 1 10); do
  USER="user${i}"
  PASS="user27${i}"
  echo "[grafana] Creando usuario ${USER}..."
  curl -s -o /dev/null -w "HTTP %{http_code}\n" -X POST "${GRAFANA_URL}/api/admin/users" \
    -u "${ADMIN_AUTH}" \
    -H "Content-Type: application/json" \
    -d "{\"name\":\"Estudiante ${i}\",\"email\":\"${USER}@lab-aiops.local\",\"login\":\"${USER}\",\"password\":\"${PASS}\"}"
done
echo "[grafana] Aprovisionamiento de user1..user10 completado."
