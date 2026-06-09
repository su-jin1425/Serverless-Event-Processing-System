from sqlalchemy import Column, Integer, Float, DateTime, String
from sqlalchemy.sql import func
from app.db.database import Base

class AnalyticsMetric(Base):
    __tablename__ = "analytics_metrics"

    id = Column(Integer, primary_key=True, index=True)
    throughput = Column(Float)
    processing_latency = Column(Float)
    error_rate = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WorkflowExecution(Base):
    __tablename__ = "workflow_executions"
    
    id = Column(String, primary_key=True, index=True)
    workflow_name = Column(String, index=True)
    execution_status = Column(String)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

class LambdaExecution(Base):
    __tablename__ = "lambda_executions"
    
    id = Column(String, primary_key=True, index=True)
    lambda_name = Column(String, index=True)
    execution_duration = Column(Float)
    execution_status = Column(String)
    executed_at = Column(DateTime(timezone=True), server_default=func.now())
