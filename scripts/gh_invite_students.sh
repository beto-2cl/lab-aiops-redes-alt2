#!/usr/bin/env bash
# Uso opcional si el repositorio es privado:
# ./scripts/gh_invite_students.sh owner/lab-aiops-redes-alt2 handle1 handle2 ... handle10
set -euo pipefail
if [ "$#" -lt 2 ]; then
  echo "Uso: $0 <owner/repo> <github_user1> [github_user2 ...]"
  exit 1
fi
REPO="$1"
shift
for USER in "$@"; do
  echo "[gh] Invitando a ${USER} al repositorio ${REPO}..."
  gh api --method PUT "repos/${REPO}/collaborators/${USER}" -f permission=push >/dev/null
done
echo "[gh] Invitaciones enviadas."
