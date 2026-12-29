import os
import json
import sqlite3
import secrets
from datetime import datetime
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel

DB_PATH = os.environ.get("DB_PATH", "/data/itsm_itil4.db")
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

app = FastAPI(title="Portal NOC & ITSM ITIL 4 — Laboratorio AIOps", version="1.0.0")
security = HTTPBasic()

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            itil_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            status TEXT NOT NULL,
            owner TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            correlated_events INTEGER DEFAULT 1,
            rca_summary TEXT DEFAULT ''
        )
    """)
    cur.execute("INSERT OR IGNORE INTO users VALUES ('admin', 'admin_aiops', 'instructor')")
    for i in range(1, 11):
        cur.execute(
            "INSERT OR IGNORE INTO users VALUES (?, ?, 'student')",
            (f"user{i}", f"user27{i}")
        )
    conn.commit()
    conn.close()

init_db()

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    conn = get_db()
    row = conn.execute("SELECT username, password, role FROM users WHERE username = ?", (credentials.username,)).fetchone()
    conn.close()
    if not row or not secrets.compare_digest(credentials.password, row["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas (use user1..user10 / user271..user2710)",
            headers={"WWW-Authenticate": "Basic"},
        )
    return dict(row)

class TicketCreate(BaseModel):
    itil_type: str = "Incident"
    severity: str = "warning"
    title: str
    description: str
    rca_summary: str = ""

class TicketUpdate(BaseModel):
    status: Optional[str] = None
    itil_type: Optional[str] = None
    rca_summary: Optional[str] = None

@app.get("/health")
def health():
    return {"status": "ok", "service": "noc-itsm-itil4", "timestamp": datetime.utcnow().isoformat() + "Z"}

@app.get("/metrics")
def prometheus_metrics():
    conn = get_db()
    open_cnt = conn.execute("SELECT COUNT(*) FROM tickets WHERE status != 'Closed'").fetchone()[0]
    total_cnt = conn.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
    conn.close()
    body = (
        f"# HELP itsm_tickets_open Tickets ITIL abiertos\n"
        f"# TYPE itsm_tickets_open gauge\n"
        f"itsm_tickets_open {open_cnt}\n"
        f"# HELP itsm_tickets_total Total de tickets ITIL\n"
        f"# TYPE itsm_tickets_total counter\n"
        f"itsm_tickets_total {total_cnt}\n"
    )
    return HTMLResponse(content=body, media_type="text/plain")

@app.get("/", response_class=HTMLResponse)
def dashboard(user=Depends(authenticate)):
    conn = get_db()
    tickets = conn.execute("SELECT * FROM tickets ORDER BY id DESC LIMIT 50").fetchall()
    conn.close()
    rows_html = "".join(
        f"<tr><td>#{t['id']}</td><td>{t['itil_type']}</td><td>{t['severity']}</td>"
        f"<td>{t['status']}</td><td>{t['owner']}</td><td>{t['title']}</td>"
        f"<td>{t['correlated_events']}</td><td>{t['rca_summary']}</td></tr>"
        for t in tickets
    )
    html = f"""
    <html><head><title>NOC ITSM ITIL 4</title>
    <style>body{{font-family:Arial,sans-serif;margin:24px;}} table{{border-collapse:collapse;width:100%;}}
    th,td{{border:1px solid #ccc;padding:8px;text-align:left;}} th{{background:#1f2937;color:#fff;}}</style>
    </head><body>
    <h1>Portal NOC &amp; ITSM ITIL 4 — Laboratorio AIOps</h1>
    <p>Sesión activa: <b>{user['username']}</b> ({user['role']}) | <a href="/docs">API Swagger</a> | <a href="/api/sot">Inventario SoT</a></p>
    <table><tr><th>ID</th><th>Práctica ITIL</th><th>Severidad</th><th>Estado</th><th>Propietario</th><th>Título</th><th>Eventos Correlacionados</th><th>RCA Asistido por IA</th></tr>
    {rows_html or '<tr><td colspan="8">Sin incidentes registrados aún.</td></tr>'}
    </table></body></html>
    """
    return HTMLResponse(content=html)

@app.get("/api/tickets")
def list_tickets(user=Depends(authenticate)):
    conn = get_db()
    rows = [dict(r) for r in conn.execute("SELECT * FROM tickets ORDER BY id DESC").fetchall()]
    conn.close()
    return {"user": user["username"], "tickets": rows}

@app.post("/api/tickets")
def create_ticket(payload: TicketCreate, user=Depends(authenticate)):
    now = datetime.utcnow().isoformat() + "Z"
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tickets (created_at, updated_at, itil_type, severity, status, owner, title, description, rca_summary) VALUES (?,?,?,?,?,?,?,?,?)",
        (now, now, payload.itil_type, payload.severity, "Open", user["username"], payload.title, payload.description, payload.rca_summary),
    )
    tid = cur.lastrowid
    conn.commit()
    conn.close()
    return {"id": tid, "status": "Open", "owner": user["username"]}

@app.patch("/api/tickets/{ticket_id}")
def update_ticket(ticket_id: int, payload: TicketUpdate, user=Depends(authenticate)):
    now = datetime.utcnow().isoformat() + "Z"
    conn = get_db()
    row = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Ticket no encontrado")
    new_status = payload.status or row["status"]
    new_type = payload.itil_type or row["itil_type"]
    new_rca = payload.rca_summary if payload.rca_summary is not None else row["rca_summary"]
    conn.execute(
        "UPDATE tickets SET status=?, itil_type=?, rca_summary=?, updated_at=? WHERE id=?",
        (new_status, new_type, new_rca, now, ticket_id),
    )
    conn.commit()
    conn.close()
    return {"id": ticket_id, "status": new_status, "itil_type": new_type, "rca_summary": new_rca}

@app.post("/api/webhooks/alertmanager")
async def alertmanager_webhook(request: Request):
    data = await request.json()
    now = datetime.utcnow().isoformat() + "Z"
    conn = get_db()
    cur = conn.cursor()
    processed = 0
    for alert in data.get("alerts", []):
        labels = alert.get("labels", {})
        ann = alert.get("annotations", {})
        title = ann.get("summary") or labels.get("alertname", "NetworkAlert")
        desc = ann.get("description", json.dumps(labels))
        sev = labels.get("severity", "warning")
        itil_type = "Incident" if sev == "critical" else "Event"
        existing = cur.execute("SELECT id, correlated_events FROM tickets WHERE title=? AND status='Open'", (title,)).fetchone()
        if existing:
            cur.execute(
                "UPDATE tickets SET correlated_events=?, updated_at=? WHERE id=?",
                (existing["correlated_events"] + 1, now, existing["id"]),
            )
        else:
            cur.execute(
                "INSERT INTO tickets (created_at, updated_at, itil_type, severity, status, owner, title, description) VALUES (?,?,?,?,?,?,?,?)",
                (now, now, itil_type, sev, "Open", "noc-automation", title, desc),
            )
        processed += 1
    conn.commit()
    conn.close()
    return {"status": "received", "processed_alerts": processed}

@app.get("/api/sot")
def source_of_truth(user=Depends(authenticate)):
    return {
        "source_of_truth": "aiops-netlab-inventory",
        "devices": [
            {"name": "r1", "role": "core-router", "os": "FRRouting 9.1", "mgmt_ip": "10.10.1.1", "protocols": ["OSPF"]},
            {"name": "r2", "role": "core-router", "os": "FRRouting 9.1", "mgmt_ip": "10.10.2.1", "protocols": ["OSPF"]},
            {"name": "r3", "role": "backup-router", "os": "FRRouting 9.1", "mgmt_ip": "10.10.13.2", "protocols": ["OSPF"]},
            {"name": "h1", "role": "edge-host", "ip": "10.10.1.10"},
            {"name": "h2", "role": "edge-host", "ip": "10.10.2.10"},
        ]
    }
