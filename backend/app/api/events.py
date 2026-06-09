import uuid
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.api import deps
from app.models.event import Event
from app.schemas.event import EventCreate, EventResponse
from app.models.user import User

from app.services.event_publisher import publish_to_eventbridge

router = APIRouter()

@router.post("/", response_model=EventResponse, status_code=202)
def create_event(
    *,
    db: Session = Depends(deps.get_db),
    event_in: EventCreate,
    current_user: User = Depends(deps.get_current_user),
    background_tasks: BackgroundTasks,
) -> Event:
    event_id = str(uuid.uuid4())
    event = Event(
        id=event_id,
        event_type=event_in.event_type,
        event_source=event_in.event_source,
        payload=event_in.payload,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    
    background_tasks.add_task(
        publish_to_eventbridge, 
        event_id=event_id, 
        event_type=event_in.event_type,
        source=event_in.event_source,
        payload=event_in.payload
    )
    
    return event

@router.get("/{id}", response_model=EventResponse)
def get_event(
    id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Event:
    event = db.query(Event).filter(Event.id == id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event
