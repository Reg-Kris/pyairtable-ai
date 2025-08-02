from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # Service configuration
    service_name: str = "pyairtable-ai"
    port: int = 8091
    log_level: str = "INFO"
    
    # CORS
    cors_origins: List[str] = ["*"]
    
    # API Keys
    gemini_api_key: str
    airtable_token: str
    internal_api_key: str = ""
    
    # Model configuration
    gemini_model: str = "gemini-2.0-flash-exp"
    thinking_budget: int = 100000
    max_tokens: int = 8192
    temperature: float = 0.7
    
    # Database
    database_url: str = "postgresql://admin:changeme@postgres:5432/pyairtablemcp"
    
    # Redis
    redis_url: str = "redis://redis:6379/0"
    
    # Rate limiting
    rate_limit_per_minute: int = 60
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
