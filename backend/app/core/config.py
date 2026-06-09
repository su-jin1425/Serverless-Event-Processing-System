from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Serverless Event Processing System"
    API_V1_STR: str = "/api/v1"
    
    ENVIRONMENT: str = "development"
    
    # DB
    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/serverless_events_db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Auth
    SECRET_KEY: str = "supersecretkey_please_change_in_production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    
    # AWS (LocalStack)
    AWS_ACCESS_KEY_ID: str = "test"
    AWS_SECRET_ACCESS_KEY: str = "test"
    AWS_REGION: str = "us-east-1"
    AWS_ENDPOINT_URL: str | None = "http://localhost:4566"
    
    class Config:
        env_file = ".env"

settings = Settings()
