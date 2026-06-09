from pydantic import BaseModel, ConfigDict
from typing import Any, Dict, Optional
from datetime import datetime
from app.models.event import EventStatus

class EventBase(BaseModel):
    event_type: str
    event_source: str
    payload: Dict[str, Any]

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: str
    processing_status: EventStatus
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)
