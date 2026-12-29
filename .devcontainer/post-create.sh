#!/usr/bin/env bash
set -euo pipefail

echo "[post-create] Instalando dependencias Python para AIOps, ITSM y Ansible..."
python3 -m pip install --upgrade pip --quiet
python3 -m pip install --quiet ansible requests pyyaml fastapi uvicorn pandas numpy scikit-learn

echo "[post-create] Configurando permisos de scripts..."
chmod +x scripts/*.sh || true

echo "[post-create] Aprovisionando perfiles de estudiantes (user1..user10)..."
python3 scripts/provision_students.py

echo "[post-create] Entorno GitHub Codespaces listo."
echo "Ejecuta: make up-noc && make up-lab"
