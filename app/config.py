from pydantic_settings import BaseSettings, SettingsConfigDict
import os
from pathlib import Path

class Settings(BaseSettings):
    """Settings class that loads configuration from environment variables (Python standard)"""
    
    # Primary Database settings (COREQA)
    ORACLE_USER: str = "SBGSOA"
    ORACLE_PASSWORD: str = "qtr_rpt1"
    ORACLE_HOST: str = "awscoreoradb01q.sbl.com"
    ORACLE_PORT: int = 1721
    ORACLE_SID: str = "coreqa"
    ORACLE_SCHEMA: str = "se2soaft"
    
    # Secondary Database settings (LCQUAL)
    LCQUAL_USER: str = "dbo"
    LCQUAL_PASSWORD: str = "dbo"
    LCQUAL_HOST: str = "awslcoradb01q.sbl.com"
    LCQUAL_PORT: int = 1721
    LCQUAL_SID: str = "lcqual"
    LCQUAL_SCHEMA: str = "dbo"
    
    # API settings
    API_DEBUG: bool = False
    API_HOST: str = "127.0.0.1"
    API_PORT: int = 8080
    API_RELOAD: bool = True
    API_TITLE: str = "SOA Filter API"
    API_VERSION: str = "1.0.0"
    
    # Logging settings
    LOGGING_LEVEL: str = "INFO"
    LOGGING_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

# Create global settings instance
settings = Settings()
