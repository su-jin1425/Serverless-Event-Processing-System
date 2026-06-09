import json
from app.core.aws import get_eventbridge_client

def publish_to_eventbridge(event_id: str, event_type: str, source: str, payload: dict):
    client = get_eventbridge_client()
    try:
        response = client.put_events(
            Entries=[
                {
                    'Source': source,
                    'DetailType': event_type,
                    'Detail': json.dumps({"event_id": event_id, "payload": payload}),
                    'EventBusName': 'serverless-event-bus'
                }
            ]
        )
        return response
    except Exception as e:
        print(f"Failed to publish event {event_id} to EventBridge: {e}")
        # Fallback to DLQ or local retry could be implemented here
        return None
