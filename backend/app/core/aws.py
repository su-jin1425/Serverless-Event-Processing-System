import boto3
from app.core.config import settings

def get_sqs_client():
    if settings.AWS_ENDPOINT_URL:
        return boto3.client(
            'sqs',
            region_name=settings.AWS_REGION,
            endpoint_url=settings.AWS_ENDPOINT_URL,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
        )
    return boto3.client('sqs', region_name=settings.AWS_REGION)

def get_eventbridge_client():
    if settings.AWS_ENDPOINT_URL:
        return boto3.client(
            'events',
            region_name=settings.AWS_REGION,
            endpoint_url=settings.AWS_ENDPOINT_URL,
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY
        )
    return boto3.client('events', region_name=settings.AWS_REGION)
