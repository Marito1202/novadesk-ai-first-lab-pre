"""API educativa para conectar backlog, commits, documentación, QA y CI/CD.

No usar en producción: sin autenticación ni autorización; datos sintéticos.
"""
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI(
    title="NovaDesk — AI Support Management API",
    version="0.1.0",
    description="API sintética para el diploma AI-First Software Architecture.",
)


@contextmanager
def database():
    path = Path(os.getenv("NOVADESK_DB", "data/novadesk.db"))
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    try:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                priority TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                assigned_to TEXT
            )"""
        )
        conn.commit()
        yield conn
    finally:
        conn.close()


class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=120)
    description: str = Field(min_length=5, max_length=500)
    priority: Literal["low", "medium", "high"] = "medium"


class TicketOut(TicketCreate):
    id: int
    status: Literal["open", "in_progress", "resolved"]
    assigned_to: str | None = None


class StatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "resolved"]

class AssigneeUpdate(BaseModel):
    assigned_to: str = Field(min_length=1, max_length=80)

    @field_validator("assigned_to")
    @classmethod
    def non_blank_assignee(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("El responsable no puede estar vacío")
        return cleaned

@app.get("/health")
def health():
    return {"status": "ok", "service": "novadesk", "environment": "demo"}


@app.post("/tickets", response_model=TicketOut, status_code=201)
def create_ticket(payload: TicketCreate):
    with database() as db:
        cursor = db.execute(
            "INSERT INTO tickets(title,description,priority,status) VALUES (?,?,?,'open')",
            (payload.title, payload.description, payload.priority),
        )
        db.commit()
        return dict(db.execute("SELECT * FROM tickets WHERE id=?", (cursor.lastrowid,)).fetchone())


@app.get("/tickets", response_model=list[TicketOut])
def list_tickets(status: Literal["open", "in_progress", "resolved"] | None = None):
    with database() as db:
        if status:
            rows = db.execute("SELECT * FROM tickets WHERE status=? ORDER BY id", (status,)).fetchall()
        else:
            rows = db.execute("SELECT * FROM tickets ORDER BY id").fetchall()
        return [dict(row) for row in rows]


@app.get("/tickets/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int):
    with database() as db:
        row = db.execute("SELECT * FROM tickets WHERE id=?", (ticket_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "Ticket no encontrado")
        return dict(row)


@app.patch("/tickets/{ticket_id}/status", response_model=TicketOut)
def change_status(ticket_id: int, payload: StatusUpdate):
    allowed = {
        "open": {"in_progress"},
        "in_progress": {"resolved", "open"},
        "resolved": set(),
    }
    with database() as db:
        row = db.execute("SELECT * FROM tickets WHERE id=?", (ticket_id,)).fetchone()
        if row is None:
            raise HTTPException(404, "Ticket no encontrado")
        if payload.status not in allowed[row["status"]]:
            raise HTTPException(
                409,
                f"Transición no permitida: {row['status']} -> {payload.status}",
            )
        db.execute("UPDATE tickets SET status=? WHERE id=?", (payload.status, ticket_id))
        db.commit()
        return dict(db.execute("SELECT * FROM tickets WHERE id=?", (ticket_id,)).fetchone())

@app.patch("/tickets/{ticket_id}/assignee", response_model=TicketOut)
def assign_ticket(ticket_id: int, payload: AssigneeUpdate):
    with database() as db:
        row = db.execute(
            "SELECT id FROM tickets WHERE id=?",
            (ticket_id,)
        ).fetchone()

        if row is None:
            raise HTTPException(404, "Ticket no encontrado")

        db.execute(
            "UPDATE tickets SET assigned_to=? WHERE id=?",
            (payload.assigned_to, ticket_id),
        )

        db.commit()

        updated = db.execute(
            "SELECT * FROM tickets WHERE id=?",
            (ticket_id,)
        ).fetchone()

        return dict(updated)