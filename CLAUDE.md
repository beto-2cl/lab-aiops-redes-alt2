# CLAUDE.md — Guía de Operación para Claude Code / OpenCode

## Propósito del Repositorio
Este repositorio despliega el **Laboratorio de AIOps y Automatización de Redes** (Alternativa 2: GitHub Codespaces + Kaggle/Colab GPU) para **10 estudiantes** (`user1` a `user10`, contraseñas `user271` a `user2710`) durante 3 semanas a costo $0 USD.

## Reglas de Ejecución para el Agente
1. **No modificar las credenciales requeridas**: `user1`..`user10` deben mantener contraseñas `user271`..`user2710` exactamente como lo define `scripts/provision_students.py`.
2. **Secuencia obligatoria de despliegue**:
   - Paso 1: Ejecutar `chmod +x scripts/*.sh .devcontainer/post-create.sh`.
   - Paso 2: Ejecutar `./scripts/bootstrap_all.sh` y confirmar que todas las validaciones pasen sin errores.
   - Paso 3: Verificar autenticación de GitHub CLI (`gh auth status`). Si no está autenticado, solicitar al usuario ejecutar `gh auth login`.
   - Paso 4: Inicializar git (`git init -b main`), hacer commit y publicar el repositorio en GitHub como **Template Repository** (`gh repo create lab-aiops-redes-alt2 --public --template --source=. --push`).
   - Paso 5: Ejecutar `./scripts/create_student_branches.sh` para crear y publicar las ramas `student/user1` a `student/user10`.
   - Paso 6: Si Docker está disponible localmente, ejecutar `make up-noc && sleep 5 && ./scripts/provision_grafana_users.sh && make verify` para probar el stack NOC/ITIL end-to-end y luego `make down` si el usuario solo desea dejarlo publicado en GitHub.
3. **Verificación de entregable final**:
   - Mostrar al usuario: (a) URL del repositorio Template en GitHub, (b) enlaces directos de creación de Codespace para cada rama `student/user1`..`student/user10`, (c) tabla resumen de `students/credentials.csv`, y (d) rutas de los cuadernos `.ipynb` en `aiops-gpu-notebooks/` listos para Kaggle/Colab.
