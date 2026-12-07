from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./helpdesk.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class DBTicket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String, unique=True, index=True)
    user_id = Column(String)
    original_title = Column(String)
    description = Column(String)
    category = Column(String)
    priority = Column(String)
    assigned_department = Column(String)
    status = Column(String, default="Açık")
    resolution_note = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, nullable=True)

    messages = relationship(
        "DBMessage",
        back_populates="ticket",
        cascade="all, delete-orphan",
        order_by="DBMessage.created_at.asc()",
    )


class DBMessage(Base):
    __tablename__ = "ticket_messages"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String, ForeignKey("tickets.ticket_id"), index=True)
    sender_role = Column(String)  # "user" veya "it"
    sender_name = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.now)

    ticket = relationship("DBTicket", back_populates="messages")


Base.metadata.create_all(bind=engine)
