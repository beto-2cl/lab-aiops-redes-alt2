# Reporte Técnico Paso a Paso — Alternativa 2: Laboratorio Virtual de AIOps y Automatización de Redes (100% Gratuito, 10 Estudiantes, 3 Semanas)

**Arquitectura:** Híbrida Desacoplada en Línea (**GitHub Codespaces** + **Kaggle Notebooks / Google Colab**)  
**Alcance:** 10 estudiantes (`user1` a `user10`, contraseñas `user271` a `user2710`) | Duración: 3 semanas | Costo: **$0 USD**  
**Compatibilidad de Automatización:** Preparado para entrega directa a **OpenCode (`opencode`)** o **Claude Code (`claude`)** desde consola.

---

## 1. Arquitectura General de la Alternativa 2

La Alternativa 2 resuelve el conflicto entre emulación de redes basada en Linux/contenedores y aceleración GPU para IA/capa física separando el laboratorio en **dos planos en línea 100% gratuitos** sincronizados mediante Git y exportación de telemetría:

```text
+-----------------------------------------------------------------------------+
|            ESTUDIANTE (user1..user10) — Navegador Web (0 instalaciones)     |
+--------------------------------------+--------------------------------------+
                                       |
         +-----------------------------+-----------------------------+
         |                                                           |
         v                                                           v
+--------------------------------------------+  +--------------------------------------------+
| PLANO A: RED, CONTENEDORES Y NOC/ITIL      |  | PLANO B: GPU VIRTUAL (IA Y CAPA FÍSICA)    |
| Plataforma: GitHub Codespaces (Gratis)     |  | Plataforma: Kaggle Notebooks (2x T4 GPU)   |
| Cuota: 120 core-h/mes (60 h reales en 2c)  |  | Cuota: ~30 h GPU/semana (90 h en 3 sem.)   |
|                                            |  | Respaldo: Google Colab (NVIDIA T4 16 GB)   |
| [Emulación y Simulación de Redes]          |  |                                            |
|  - Containerlab (FRR + Linux Hosts + gNMI) |  | [Simulación Capa Física 5G/6G]             |
|  - ns-3 (Contenedor Docker, trazas/PCAP)   |  |  - NVIDIA Sionna (OFDM, MIMO, canal RF)    |
|                                            |  |                                            |
| [Stack NOC + ITIL 4 + Automatización]      |  | [Pipeline AIOps en GPU]                    |
|  - Prometheus + Alertmanager + Grafana     |  |  - Detección de Anomalías (Autoencoder/IF) |
|  - Portal ITSM ITIL 4 (FastAPI + SQLite)   |  |  - Correlación de Eventos                  |
|  - Inventario Source-of-Truth (YAML/API)   |  |  - Análisis de Causa Raíz (RCA + LLM)      |
|  - Ansible Runbooks (Remediación cerrada)  |  |                                            |
+----------------------+---------------------+  +----------------------+---------------------+
                       |                                               |
                       +--------> [Git / telemetry_exports/] <---------+
                                  (métricas CSV, alertas JSON,
                                   trazas ns-3 y datasets Sionna)
```

---

## 2. Gestión de Cuentas y Credenciales (`user1`–`user10` / `user271`–`user2710`)

### Nota Técnica Crítica sobre Cuentas Externas vs. Cuentas del Laboratorio
Las plataformas externas gratuitas (**GitHub** y **Kaggle/Google**) aplican protecciones anti-bot (CAPTCHA, verificación por correo y verificación telefónica SMS) y políticas de Términos de Servicio que impiden que un script o agente CLI (`opencode` o `claude-code`) registre automáticamente cuentas masivas en esos portales.

Para resolver esto de forma limpia, replicable y 100% automatizada en consola, el proyecto divide el aprovisionamiento en dos capas:

1. **Capa Interna del Laboratorio (100% automatizada por script):**
   - El script `scripts/provision_students.py` crea y configura automáticamente los **10 usuarios genéricos**:
     - Usuarios: `user1`, `user2`, ..., `user10`
     - Contraseñas: `user271`, `user272`, ..., `user2710`
   - Estas credenciales se aprovisionan automáticamente en:
     - **Portal NOC / ITSM ITIL 4** (`http://localhost:8080`): login individual, cola de incidentes, problemas y cambios por estudiante.
     - **Grafana** (`http://localhost:3000`): 10 cuentas de usuario aprovisionadas vía API (`scripts/provision_grafana_users.sh`).
     - **Ramas Git y Workspaces aislados**: `student/user1` a `student/user10` y directorios `students/user1/` a `students/user10/` con su `.env` dedicado.
     - **Archivo maestro de credenciales**: `students/credentials.csv` y `students/credentials.json` para entrega directa por el docente.

2. **Capa de Acceso Cloud Gratuito (1 clic por estudiante):**
   - El docente (asistido por `opencode` o `claude-code`) publica este repositorio en GitHub como **Template Repository** mediante `gh repo create`.
   - Cada estudiante ingresa con su cuenta gratuita de GitHub (sin tarjeta) y hace clic en **"Use this template" → "Open in a codespace"** (o abre un Codespace sobre su rama `student/userN`), obteniendo sus 60 horas gratuitas de Codespaces (2 vCPUs / 8 GB RAM) en un entorno 100% aislado.
   - Para el Plano B (GPU), cada estudiante importa los dos cuadernos `.ipynb` de `aiops-gpu-notebooks/` en su cuenta gratuita de **Kaggle Notebooks** (activando acelerador **GPU T4 x2**) o **Google Colab**.

---

## 3. Guía Paso a Paso Detallada de Implementación

### Fase 0: Preparación de la Consola Local (Docente o Agente IA)
**Prerrequisitos mínimos en la máquina donde se descomprime el ZIP:**
- `bash`, `git`, `python3` (3.10+), `docker` (opcional en local si se valida en Codespaces).
- GitHub CLI (`gh`) autenticado (`gh auth login`) para publicar el repositorio en línea.
- Agente de código en consola: **OpenCode** (`opencode`) o **Claude Code** (`claude`).

```bash
# 1. Descomprimir el proyecto
unzip lab-aiops-redes-alt2.zip
cd lab-aiops-redes-alt2

# 2. Dar permisos de ejecución a scripts
chmod +x scripts/*.sh .devcontainer/post-create.sh

# 3. Ejecutar validación y aprovisionamiento inicial de user1..user10
./scripts/bootstrap_all.sh
```

### Fase 1: Aprovisionamiento Automático de los 10 Estudiantes (`user1`..`user10`)
El script `scripts/provision_students.py` genera:
- `students/credentials.csv` y `students/credentials.json`.
- 10 archivos `students/user{1..10}/.env` con subred aislada, prefijo de telemetría, usuario y contraseña (`user271`..`user2710`).
- Registro inicial en la base de datos SQLite del portal NOC/ITIL 4.

```bash
python3 scripts/provision_students.py
cat students/credentials.csv
```

### Fase 2: Publicación en Línea en GitHub (Template para Codespaces)
Desde consola (o ejecutado automáticamente por OpenCode / Claude Code):

```bash
# Inicializar Git si no existe
git init -b main
git add .
git commit -m "feat: initial AIOps & Network Automation Lab (Alt 2 - 10 students)"

# Crear repositorio en GitHub marcado como Template Repository
gh repo create lab-aiops-redes-alt2 --public --template --source=. --push

# Crear las 10 ramas individuales student/user1 .. student/user10 y subirlas
./scripts/create_student_branches.sh
```

> **Nota sobre visibilidad:** Si el curso requiere repositorio privado, cambiar `--public` por `--private` y usar `./scripts/gh_invite_students.sh` con la lista de usuarios GitHub de los 10 estudiantes.

### Fase 3: Arranque del Plano A en GitHub Codespaces (Por Estudiante)
1. El estudiante abre el repositorio en GitHub y selecciona **Code → Codespaces → Create codespace on `student/userN`** (máquina **2-core, 8 GB RAM** para maximizar las 60 horas gratis/mes).
2. GitHub construye automáticamente el `.devcontainer/devcontainer.json` (basado en la imagen oficial de **Containerlab** con Docker-in-Docker, Python 3, Ansible y `gNMIc`) y ejecuta `.devcontainer/post-create.sh`.
3. En la terminal integrada de VS Code Web, el estudiante ejecuta:

```bash
# Cargar su perfil (ejemplo para user1)
export STUDENT_USER=user1
export STUDENT_PASS=user271

# Levantar el stack NOC + ITIL 4 (Prometheus, Alertmanager, Grafana, Portal ITSM)
make up-noc

# Aprovisionar usuarios user1..user10 en Grafana
make provision-grafana

# Desplegar la topología de red en Containerlab (3 routers FRR + 2 hosts Linux)
make up-lab

# Verificar estado de contenedores y puertos expuestos
make verify
```

**Puertos disponibles automáticamente en Codespaces (Port Forwarding HTTPS):**
- `3000`: **Grafana** (login `user1` / `user271`, ..., `user10` / `user2710`)
- `8080`: **Portal NOC / ITSM ITIL 4** (login `user1` / `user271`, ..., `user10` / `user2710`)
- `9090`: **Prometheus** (métricas de red y alertas en tiempo real)
- `9093`: **Alertmanager** (enrutamiento de alertas hacia el webhook del Portal ITIL 4)

### Fase 4: Simulación Multi-Tecnología y Generación de Telemetría (Semana 1)
1. **Containerlab (Routing / SDN / Telemetría):**
   - Los routers FRR (`r1`, `r2`, `r3`) y hosts (`h1`, `h2`) generan tráfico sintético y métricas exportadas a Prometheus.
   - Inyección de fallos controlados (latencia, pérdida de paquetes o caída de interfaz):
     ```bash
     ./scripts/inject_faults.sh loss h1 eth1 25%
     # Para revertir:
     ./scripts/inject_faults.sh clear h1 eth1
     ```
2. **ns-3 (Simulación de eventos discretos):**
   - Ejecución de simulación discreta de congestión IP y exportación de trazas CSV:
     ```bash
     make run-ns3
     ```
3. **Exportación de telemetría hacia el Plano B (GPU):**
   ```bash
   make export
   # Genera telemetry_exports/noc_telemetry_<timestamp>.json
   ```

### Fase 5: Ejecución del Plano B en GPU Virtual — Kaggle Notebooks / Google Colab (Semana 2)
1. El estudiante ingresa a **Kaggle.com → Code → New Notebook** (o **Google Colab**).
2. En Kaggle, activa **Settings → Accelerator → GPU T4 x2** y **Internet → On**.
3. Sube o importa los cuadernos desde `aiops-gpu-notebooks/`:
   - **`01_sionna_phy_fault_simulation.ipynb`**: Instala `sionna` en GPU, simula enlaces 5G/OFDM con variación de SNR e interferencia RF, y exporta un dataset de anomalías de capa física (`sionna_phy_telemetry.csv`).
   - **`02_aiops_anomaly_correlation_rca.ipynb`**: Combina los datasets de Containerlab, ns-3 y NVIDIA Sionna; entrena un **Autoencoder en PyTorch (GPU)** + **Isolation Forest** para detección de anomalías; aplica **correlación de eventos** y genera un reporte JSON de **RCA** listo para el Portal ITSM ITIL 4.

### Fase 6: Integración ITIL 4 y Remediación Automatizada en el NOC (Semana 3)
1. Las alertas de Prometheus pasan a **Alertmanager**, que dispara un webhook automático hacia `http://itsm-api:8080/api/webhooks/alertmanager`.
2. El **Portal ITSM ITIL 4** correlaciona eventos repetidos en un único **Incidente ITIL** y permite escalarlo a **Registro de Problema (RCA)** con la salida del cuaderno de Kaggle.
3. El estudiante ejecuta el *runbook* de remediación en lazo cerrado con **Ansible**:
   ```bash
   make remediate
   ```
4. El playbook restaura la configuración de red en Containerlab, limpia el fallo en `net-exporter` y registra el cierre del cambio en el Portal ITSM vía API REST.

---

## 4. Control de Cuotas Gratuitas (3 Semanas, 10 Estudiantes)

| Recurso | Cuota Gratuita / Estudiante | Consumo Estimado (3 Semanas) | Margen de Seguridad |
| :--- | :--- | :--- | :--- |
| **GitHub Codespaces (2 vCPU)** | 120 core-h/mes (= **60 horas reales**) | ~24–36 horas (8–12 h/semana) | Alto (configurar *idle timeout* en 15 min) |
| **Kaggle Notebooks (2× T4 GPU)** | **~30 horas GPU/semana** (= 90 h en 3 sem.) | ~12–18 horas GPU totales | Muy alto |
| **Google Colab (T4 GPU)** | Dinámico (sesiones hasta 12 h) | Respaldo de emergencia | Contingencia $0 |
| **Costo Total del Curso** | **$0 USD** | **$0 USD** | **$0 USD** |

---

## 5. Cómo Pasar este Proyecto a OpenCode o Claude Code

Una vez descomprimido el ZIP en tu consola:

### Opción A: Usando Claude Code (`claude`)
```bash
cd lab-aiops-redes-alt2
claude "Lee CLAUDE.md y OPENCODE_PROMPT.md. Ejecuta el bootstrap completo, valida el stack, aprovisiona los 10 usuarios (user1..user10 / user271..user2710), publica el repositorio template en GitHub con las 10 ramas student/user1..user10 y entrégame el reporte final de URLs y credenciales listas."
```

### Opción B: Usando OpenCode (`opencode`)
```bash
cd lab-aiops-redes-alt2
opencode
# Dentro de OpenCode, pega el contenido de OPENCODE_PROMPT.md
```
