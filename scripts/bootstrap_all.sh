#!/usr/bin/env bash
set -euo pipefail

echo "=================================================================="
echo " Bootstrap — Laboratorio AIOps y Automatización de Redes (Alt 2)  "
echo "=================================================================="

python3 scripts/provision_students.py

echo "[check] Validando sintaxis de archivos Python..."
python3 -m py_compile scripts/provision_students.py scripts/export_telemetry.py \
  simulators/ns3/run_ns3_telemetry.py noc-itil/itsm_api/app.py noc-itil/net_exporter/exporter.py

echo "[check] Validando archivos JSON y notebooks .ipynb..."
python3 -c '
import json, glob
for p in [".devcontainer/devcontainer.json", "students/credentials.json"] + glob.glob("aiops-gpu-notebooks/*.ipynb"):
    with open(p, encoding="utf-8") as f:
        json.load(f)
    print("  OK JSON:", p)
'

echo "[check] Verificando herramientas disponibles en consola:"
for bin in git gh docker python3; do
  if command -v "$bin" >/dev/null 2>&1; then
    echo "  [OK] $bin -> $(command -v "$bin")"
  else
    echo "  [WARN] $bin no encontrado en PATH"
  fi
done

echo ""
echo "Bootstrap finalizado. Revisa students/credentials.csv y REPORTE_PASO_A_PASO_ALTERNATIVA_2.md."
