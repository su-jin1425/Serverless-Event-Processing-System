# Serverless Event Processing System

Production-grade Serverless Event Processing platform capable of handling high-volume asynchronous events through cloud-native orchestration.

## Architecture

```mermaid
graph TD
    subgraph "External"
        Client[Client / API Caller]
        IoT[IoT Devices]
    end

    subgraph "API Gateway Layer"
        AGW[AWS API Gateway / Nginx]
        FastAPI[FastAPI Ingestion]
    end

    subgraph "Serverless Event Bus"
        EB[AWS EventBridge]
        SQS_Main[SQS Processing Queue]
        SQS_DLQ[SQS Dead Letter Queue]
        SNS[SNS Notification]
    end

    subgraph "Compute Layer"
        Lambda[AWS Lambda Processor]
        Celery[Celery Async Workers]
    end

    subgraph "Persistence & State"
        PG[(PostgreSQL)]
        DDB[(DynamoDB Idempotency)]
        Redis[(Redis Streams / Cache)]
    end

    subgraph "Observability"
        Prometheus[Prometheus]
        Grafana[Grafana Dashboards]
    end

    %% Flow
    Client --> AGW
    IoT --> AGW
    AGW --> FastAPI
    
    FastAPI --> Redis
    FastAPI --> EB
    FastAPI --> PG
    
    EB --> SQS_Main
    EB --> SNS
    
    SQS_Main --> Lambda
    Lambda --> DDB
    Lambda --> PG
    Lambda -.->|Failed| SQS_DLQ
    
    Redis --> Celery
    Celery --> PG
    
    FastAPI -.-> Prometheus
    Prometheus --> Grafana
```

## Features

- **Event-Driven Serverless Architecture:** Scalable asynchronous processing workflows via AWS EventBridge and SQS.
- **Idempotency guarantees:** O(1) state resolution via DynamoDB to prevent duplicate event executions.
- **Resilient Workflows:** Built-in DLQ (Dead Letter Queue) and automatic retry mechanisms via Celery and Step Functions logic.
- **Enterprise Observability:** Prometheus and Grafana integration for real-time throughput and latency analytics.

## Tech Stack

- **Backend:** Python, FastAPI, Celery
- **Data & Caching:** PostgreSQL, Redis, DynamoDB
- **Infrastructure:** AWS (Lambda, EventBridge, SQS, API Gateway), Terraform, Docker Compose
- **Frontend:** Next.js (React), TailwindCSS

## Quick Start (Local)

1. **Start Services:**
   ```bash
   docker-compose up --build -d
   ```

2. **Run Migrations:**
   ```bash
   docker-compose exec backend alembic upgrade head
   ```

3. **Access Services:**
   - Frontend: `http://localhost:3000`
   - Backend API Docs: `http://localhost:8000/docs`
   - Grafana: `http://localhost:3001`