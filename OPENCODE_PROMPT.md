Actúa como Ingeniero DevOps/SRE y Arquitecto de Laboratorios de Redes.
Lee `CLAUDE.md` y `REPORTE_PASO_A_PASO_ALTERNATIVA_2.md` en este directorio.

Tu objetivo es dejar completamente listo, validado y publicado en línea el entorno de laboratorio de la Alternativa 2 (GitHub Codespaces + Kaggle/Colab GPU) para 10 estudiantes (`user1` a `user10`, contraseñas `user271` a `user2710`):

1. Revisa permisos y ejecuta `./scripts/bootstrap_all.sh` para aprovisionar las 10 cuentas, sus archivos `.env`, y validar todos los YAML, JSON, Python y notebooks `.ipynb`.
2. Si Docker está disponible en esta máquina, valida que `noc-itil/docker-compose.yml` levanta correctamente (`make up-noc`), aprovisiona los usuarios en Grafana (`./scripts/provision_grafana_users.sh`) y valida el endpoint de salud del Portal ITSM ITIL 4 (`http://localhost:8080/health`).
3. Verifica si `gh` está autenticado (`gh auth status`). Si lo está, inicializa el repositorio Git, publícalo en GitHub como Template Repository (`lab-aiops-redes-alt2`) y ejecuta `./scripts/create_student_branches.sh` para crear y subir las 10 ramas `student/user1` a `student/user10`. Si `gh` no está autenticado, indícame el comando exacto para autenticarme y continúa en cuanto te confirme.
4. Genera al final un resumen operativo con:
   - URL del repositorio Template en GitHub.
   - Enlaces directos de Codespaces para `user1`..`user10`.
   - Tabla de credenciales (`user1`–`user10` / `user271`–`user2710`) para Grafana y Portal ITSM ITIL 4.
   - Instrucciones de 3 pasos para que cada estudiante cargue los 2 notebooks de `aiops-gpu-notebooks/` en Kaggle (GPU T4 x2).
