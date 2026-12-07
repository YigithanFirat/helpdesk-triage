from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field

TicketStatus = Literal["Açık", "İnceleniyor", "Bilgi Bekleniyor", "Çözüldü", "Reddedildi"]
SenderRole = Literal["user", "it"]


class TicketIncoming(BaseModel):
    user_id: str = Field(..., min_length=2)
    title: str = Field(..., min_length=3)
    description: str = Field(..., min_length=5)


class TicketUpdate(BaseModel):
    status: TicketStatus
    resolution_note: Optional[str] = None


class MessageCreate(BaseModel):
    sender_role: SenderRole
    sender_name: str = Field(..., min_length=2)
    message: str = Field(..., min_length=1)


class MessageOut(BaseModel):
    id: int
    ticket_id: str
    sender_role: str
    sender_name: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True


class TicketProcessed(BaseModel):
    ticket_id: str
    user_id: str
    original_title: str
    description: str
    category: str
    priority: str
    assigned_department: str
    status: str
    resolution_note: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    messages: list[MessageOut] = []

    class Config:
        from_attributes = True
