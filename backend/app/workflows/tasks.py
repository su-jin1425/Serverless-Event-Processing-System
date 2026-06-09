from app.core.celery_app import celery_app
from app.db.database import SessionLocal
from app.models.event import Event, EventStatus
from app.models.analytics import WorkflowExecution
from datetime import datetime

@celery_app.task(bind=True, max_retries=3)
def process_event_workflow(self, event_id: str):
    db = SessionLocal()
    try:
        event = db.query(Event).filter(Event.id == event_id).first()
        if not event:
            return "Event not found"
            
        event.processing_status = EventStatus.processing
        db.commit()
        
        execution = WorkflowExecution(
            id=f"wf_{event_id}",
            workflow_name="standard_event_processing",
            execution_status="running"
        )
        db.add(execution)
        db.commit()
        
        # Heavy computation / external API call would go here
        
        event.processing_status = EventStatus.completed
        execution.execution_status = "completed"
        execution.completed_at = datetime.utcnow()
        db.commit()
        
        return f"Event {event_id} processed successfully"
    except Exception as exc:
        db.rollback()
        try:
            self.retry(exc=exc, countdown=5)
        except self.MaxRetriesExceededError:
            event = db.query(Event).filter(Event.id == event_id).first()
            if event:
                event.processing_status = EventStatus.failed
                db.commit()
            return f"Event {event_id} failed permanently"
    finally:
        db.close()
