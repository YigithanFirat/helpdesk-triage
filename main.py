import uuid
from datetime import datetime
from pathlib import Path
from typing import Generator

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session, joinedload

from classifier import TicketClassifier
from database import DBMessage, DBTicket, SessionLocal
from models import (
    MessageCreate,
    MessageOut,
    TicketIncoming,
    TicketProcessed,
    TicketUpdate,
)

app = FastAPI(
    title="Akıllı HelpDesk Triage API",
    description="IT destek biletlerini analiz eden, yöneten ve bilet içi mesajlaşma sunan servis.",
    version="2.2.0",
)

analyzer = TicketClassifier()
BASE_DIR = Path(__file__).resolve().parent


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", include_in_schema=False)
async def serve_user_portal():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/admin", include_in_schema=False)
async def serve_admin_portal():
    return FileResponse(BASE_DIR / "admin.html")


@app.post("/api/v1/tickets/", response_model=TicketProcessed)
async def process_new_ticket(ticket: TicketIncoming, db: Session = Depends(get_db)):
    full_text = f"{ticket.title} {ticket.description}"
    category, priority, department = analyzer.analyze(full_text)

    ticket_uid = f"TCK-{str(uuid.uuid4())[:8].upper()}"

    db_ticket = DBTicket(
        ticket_id=ticket_uid,
        user_id=ticket.user_id,
        original_title=ticket.title,
        description=ticket.description,
        category=category,
        priority=priority,
        assigned_department=department,
        status="Açık",
    )

    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket


@app.get("/api/v1/tickets/", response_model=list[TicketProcessed])
async def get_all_tickets(db: Session = Depends(get_db)):
    return (
        db.query(DBTicket)
        .options(joinedload(DBTicket.messages))
        .order_by(DBTicket.created_at.desc())
        .all()
    )

@app.get("/api/v1/users/{user_id}/tickets", response_model=list[TicketProcessed])
async def get_user_tickets(user_id: str, db: Session = Depends(get_db)):
    return (
        db.query(DBTicket)
        .options(joinedload(DBTicket.messages))
        .filter(DBTicket.user_id.ilike(user_id.strip()))
        .order_by(DBTicket.created_at.desc())
        .all()
    )

@app.get("/api/v1/tickets/{ticket_id}", response_model=TicketProcessed)
async def get_single_ticket(ticket_id: str, db: Session = Depends(get_db)):
    db_ticket = (
        db.query(DBTicket)
        .options(joinedload(DBTicket.messages))
        .filter(DBTicket.ticket_id == ticket_id.upper())
        .first()
    )
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Bilet bulunamadı.")
    return db_ticket


@app.patch("/api/v1/tickets/{ticket_id}", response_model=TicketProcessed)
async def update_ticket_status(
    ticket_id: str, payload: TicketUpdate, db: Session = Depends(get_db)
):
    db_ticket = db.query(DBTicket).filter(DBTicket.ticket_id == ticket_id.upper()).first()
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Bilet bulunamadı.")

    db_ticket.status = payload.status
    db_ticket.resolution_note = payload.resolution_note
    db_ticket.updated_at = datetime.now()

    db.commit()
    db.refresh(db_ticket)
    return db_ticket


@app.post("/api/v1/tickets/{ticket_id}/messages", response_model=MessageOut)
async def add_ticket_message(
    ticket_id: str, payload: MessageCreate, db: Session = Depends(get_db)
):
    db_ticket = db.query(DBTicket).filter(DBTicket.ticket_id == ticket_id.upper()).first()
    if not db_ticket:
        raise HTTPException(status_code=404, detail="Bilet bulunamadı.")

    new_msg = DBMessage(
        ticket_id=db_ticket.ticket_id,
        sender_role=payload.sender_role,
        sender_name=payload.sender_name,
        message=payload.message,
    )
    db.add(new_msg)
    db.commit()
    db.refresh(new_msg)
    return new_msg
