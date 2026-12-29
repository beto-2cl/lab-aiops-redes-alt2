#!/usr/bin/env bash
set -euo pipefail

CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)
for i in $(seq 1 10); do
  BR="student/user${i}"
  if git show-ref --verify --quiet "refs/heads/${BR}"; then
    echo "[git] Rama ${BR} ya existe."
  else
    git branch "${BR}"
    echo "[git] Rama ${BR} creada."
  fi
  if git remote get-url origin >/dev/null 2>&1; then
    git push -u origin "${BR}"
  fi
done
git checkout "${CURRENT_BRANCH}"
echo "[git] Ramas student/user1..student/user10 listas."
