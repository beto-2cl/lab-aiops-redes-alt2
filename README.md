# Laboratorio de AIOps y Automatización de Redes (Alternativa 2 — 100% Gratuito)

Entorno virtual en línea para **10 estudiantes** durante **3 semanas** a **$0 USD**, basado en **GitHub Codespaces** (Containerlab, ns-3, Prometheus, Alertmanager, Grafana, Portal ITSM ITIL 4, Ansible) + **Kaggle Notebooks / Google Colab** (GPU 2× NVIDIA T4 para **NVIDIA Sionna** y modelos **AIOps / RCA**).

## Inicio Rápido en Consola

```bash
chmod +x scripts/*.sh .devcontainer/post-create.sh
./scripts/bootstrap_all.sh
```

## Comandos Principales (`Makefile`)

| Comando | Descripción |
| :--- | :--- |
| `make provision` | Genera credenciales y entornos `user1`–`user10` (`user271`–`user2710`) |
| `make up-noc` | Levanta Prometheus, Alertmanager, Grafana y Portal ITSM ITIL 4 |
| `make provision-grafana` | Crea las cuentas `user1`–`user10` en Grafana vía API |
| `make up-lab` | Despliega la topología de red en Containerlab (FRR + Hosts) |
| `make run-ns3` | Ejecuta simulación ns-3 y genera trazas de telemetría |
| `make inject-fault` | Inyecta pérdida de paquetes/latencia controlada para disparar alertas |
| `make export` | Exporta métricas y alertas a `telemetry_exports/` para Kaggle/Colab |
| `make remediate` | Ejecuta runbook Ansible de remediación ITIL en lazo cerrado |
| `make verify` | Verifica salud de servicios, APIs y contenedores |
| `make down` | Detiene topología y stack NOC para ahorrar horas de Codespaces |

## Documentación Completa
- Reporte paso a paso detallado: `REPORTE_PASO_A_PASO_ALTERNATIVA_2.md`
- Instrucciones para Claude Code: `CLAUDE.md`
- Prompt listo para OpenCode / Claude Code: `OPENCODE_PROMPT.md`
