#!/usr/bin/env python3
"""
Aprovisiona automáticamente los 10 entornos genéricos de estudiantes:
  Usuarios:    user1 .. user10
  Contraseñas: user271 .. user2710
"""
import os
import csv
import json

STUDENTS_DIR = "students"
os.makedirs(STUDENTS_DIR, exist_ok=True)

students = []
for i in range(1, 11):
    username = f"user{i}"
    password = f"user27{i}"
    branch = f"student/{username}"
    subnet = f"10.20.{i}.0/24"
    record = {
        "student_id": i,
        "username": username,
        "password": password,
        "git_branch": branch,
        "lab_subnet": subnet,
        "grafana_url": "http://localhost:3000",
        "itsm_itil4_url": "http://localhost:8080",
        "prometheus_url": "http://localhost:9090",
    }
    students.append(record)

    s_dir = os.path.join(STUDENTS_DIR, username)
    os.makedirs(s_dir, exist_ok=True)
    env_content = (
        f"STUDENT_ID={i}\n"
        f"STUDENT_USER={username}\n"
        f"STUDENT_PASS={password}\n"
        f"GIT_BRANCH={branch}\n"
        f"LAB_SUBNET={subnet}\n"
        f"ITSM_URL=http://localhost:8080\n"
        f"GRAFANA_URL=http://localhost:3000\n"
    )
    with open(os.path.join(s_dir, ".env"), "w", encoding="utf-8") as f:
        f.write(env_content)

csv_path = os.path.join(STUDENTS_DIR, "credentials.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(students[0].keys()))
    writer.writeheader()
    writer.writerows(students)

json_path = os.path.join(STUDENTS_DIR, "credentials.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(students, f, indent=2)

print(f"[provision] 10 estudiantes aprovisionados correctamente en {csv_path} y {json_path}")
