.PHONY: provision up-noc provision-grafana up-lab run-ns3 inject-fault clear-fault export remediate verify down

provision:
	python3 scripts/provision_students.py

up-noc:
	docker compose -f noc-itil/docker-compose.yml up -d --build

provision-grafana:
	bash scripts/provision_grafana_users.sh

up-lab:
	sudo containerlab deploy -t topologies/aiops-lab.clab.yml --reconfigure

run-ns3:
	python3 simulators/ns3/run_ns3_telemetry.py

inject-fault:
	bash scripts/inject_faults.sh loss h1 eth1 25%

clear-fault:
	bash scripts/inject_faults.sh clear h1 eth1

export:
	python3 scripts/export_telemetry.py

remediate:
	ansible-playbook automation/ansible/remediate_link.yml

verify:
	@echo "--- Estado Contenedores NOC ---"
	docker compose -f noc-itil/docker-compose.yml ps
	@echo "--- Salud Portal ITSM ITIL 4 ---"
	curl -s http://localhost:8080/health || echo "ITSM no activo aún"
	@echo ""

down:
	docker compose -f noc-itil/docker-compose.yml down
	sudo containerlab destroy -t topologies/aiops-lab.clab.yml --cleanup || true
