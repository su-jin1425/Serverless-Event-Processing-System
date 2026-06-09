output "sqs_queue_url" {
  value = aws_sqs_queue.event_processing_queue.url
}

output "event_bus_name" {
  value = aws_cloudwatch_event_bus.serverless_event_bus.name
}

output "dynamodb_table_name" {
  value = aws_dynamodb_table.event_state.name
}
