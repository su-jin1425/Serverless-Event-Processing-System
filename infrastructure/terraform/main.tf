terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region                      = var.aws_region
  access_key                  = "test"
  secret_key                  = "test"
  s3_use_path_style           = true
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true

  endpoints {
    apigateway     = "http://localhost:4566"
    cloudformation = "http://localhost:4566"
    cloudwatch     = "http://localhost:4566"
    dynamodb       = "http://localhost:4566"
    eventbridge    = "http://localhost:4566"
    iam            = "http://localhost:4566"
    lambda         = "http://localhost:4566"
    s3             = "http://localhost:4566"
    sns            = "http://localhost:4566"
    sqs            = "http://localhost:4566"
    stepfunctions  = "http://localhost:4566"
  }
}

# --- SQS Queues ---
resource "aws_sqs_queue" "event_processing_dlq" {
  name = "event-processing-dlq"
}

resource "aws_sqs_queue" "event_processing_queue" {
  name                       = "event-processing-queue"
  visibility_timeout_seconds = 300
  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.event_processing_dlq.arn
    maxReceiveCount     = 3
  })
}

# --- SNS Topics ---
resource "aws_sns_topic" "event_notifications" {
  name = "event-notifications-topic"
}

# --- DynamoDB Table ---
resource "aws_dynamodb_table" "event_state" {
  name           = "EventState"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "id"

  attribute {
    name = "id"
    type = "S"
  }
}

# --- EventBridge Bus ---
resource "aws_cloudwatch_event_bus" "serverless_event_bus" {
  name = "serverless-event-bus"
}

resource "aws_cloudwatch_event_rule" "all_events_rule" {
  name           = "all-events-rule"
  event_bus_name = aws_cloudwatch_event_bus.serverless_event_bus.name
  event_pattern  = jsonencode({
    "source" : ["api.ingestion"]
  })
}

resource "aws_cloudwatch_event_target" "sqs_target" {
  rule           = aws_cloudwatch_event_rule.all_events_rule.name
  event_bus_name = aws_cloudwatch_event_bus.serverless_event_bus.name
  target_id      = "SendToSQS"
  arn            = aws_sqs_queue.event_processing_queue.arn
}
