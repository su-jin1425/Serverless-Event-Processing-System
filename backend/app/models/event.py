from sqlalchemy import Column, Integer, String, DateTime, Enum, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.db.database import Base

class EventStatus(str, enum.Enum):
    pending = "pending"
    processing = "processing"
    completed = "completed"
    failed = "failed"

class Event(Base):
    __tablename__ = "events"

    id = Column(String, primary_key=True, index=True) # UUID string
    event_type = Column(String, index=True)
    event_source = Column(String, index=True)
    payload = Column(JSON)
    processing_status = Column(Enum(EventStatus), default=EventStatus.pending)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class EventLog(Base):
    __tablename__ = "event_logs"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String, ForeignKey("events.id"))
    execution_logs = Column(String)
    log_level = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class DeadLetterEvent(Base):
    __tablename__ = "dead_letter_events"

    id = Column(Integer, primary_key=True, index=True)
    original_event_id = Column(String, ForeignKey("events.id"))
    failure_reason = Column(String)
    retry_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
