import json
import os
import boto3

endpoint_url = os.environ.get('AWS_ENDPOINT_URL')
if endpoint_url:
    dynamodb = boto3.client('dynamodb', endpoint_url=endpoint_url)
else:
    dynamodb = boto3.client('dynamodb')

TABLE_NAME = os.environ.get('DYNAMODB_TABLE_NAME', 'EventState')

def lambda_handler(event, context):
    print("Received event:", json.dumps(event))
    
    for record in event.get('Records', []):
        try:
            body = json.loads(record['body'])
            
            detail = body.get('detail', {})
            event_id = detail.get('event_id')
            payload = detail.get('payload', {})
            
            if not event_id:
                print("No event_id found, skipping.")
                continue
                
            try:
                dynamodb.put_item(
                    TableName=TABLE_NAME,
                    Item={'id': {'S': event_id}},
                    ConditionExpression='attribute_not_exists(id)'
                )
                print(f"Processing event {event_id}: {payload}")
                
            except dynamodb.exceptions.ConditionalCheckFailedException:
                print(f"Event {event_id} already processed. Skipping.")
                
        except Exception as e:
            print(f"Error processing record: {e}")
            raise e
            
    return {"statusCode": 200, "body": "Success"}
