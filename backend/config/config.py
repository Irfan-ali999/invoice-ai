from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional

class Settings(BaseSettings):
    # ==========================================
    # Application Settings
    # ==========================================
    PROJECT_NAME: str = "AI Invoice Management System"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    ENV: str = "development"
    DEBUG: bool = True
    APP_PORT: int = Field(default=8000, ge=1, le=65535)

    # CORS Origins
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",   # Frontend local dev port
        "http://localhost:8000",   # Backend local dev port
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ]

    # ==========================================
    # Database Configurations
    # ==========================================
    DB_HOST: str = "localhost"
    DB_PORT: int = Field(default=3306, ge=1, le=65535)
    DB_NAME: str = "invoice_db"
    DB_USER: str = "dbuser"
    DB_PASSWORD: str = "dbpassword"
    
    # DB Pool configs (Production ready settings)
    DB_POOL_SIZE: int = Field(default=10, ge=1)
    DB_MAX_OVERFLOW: int = Field(default=20, ge=0)
    DB_POOL_RECYCLE: int = Field(default=1800, ge=1)  # 30 minutes
    DB_POOL_TIMEOUT: int = Field(default=30, ge=1)

    @property
    def SQLALCHEMY_DATABASE_URI(self) -> str:
        return f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    # ==========================================
    # JWT & Authentication Configurations
    # ==========================================
    SECRET_KEY: str = Field(default="supersecretkeychangeinproduction1234567890")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=1440, ge=1) # 1 day standard

    # ==========================================
    # AI / LLM Integrations
    # ==========================================
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    GEMINI_API_KEY: Optional[str] = None

    # ==========================================
    # Google Drive Integration Configurations
    # ==========================================
    GOOGLE_DRIVE_API_KEY: Optional[str] = None
    GOOGLE_DRIVE_CLIENT_ID: Optional[str] = None
    GOOGLE_DRIVE_CLIENT_SECRET: Optional[str] = None
    GOOGLE_DRIVE_FOLDER_ID: Optional[str] = None

    # ==========================================
    # Email Configurations (SMTP)
    # ==========================================
    SMTP_HOST: Optional[str] = None
    SMTP_PORT: Optional[int] = Field(default=587, ge=1, le=65535)
    SMTP_USER: Optional[str] = None
    SMTP_PASSWORD: Optional[str] = None
    SMTP_FROM_EMAIL: Optional[str] = None

    # ==========================================
    # Logging Configurations
    # ==========================================
    LOG_LEVEL: str = "INFO"
    LOG_DIR: str = "logs"
    LOG_ROTATION: str = "00:00"
    LOG_RETENTION: str = "30 days"

    # Validators
    @field_validator("LOG_LEVEL")
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        valid_levels = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}
        upper_v = v.upper()
        if upper_v not in valid_levels:
            raise ValueError(f"LOG_LEVEL must be one of {valid_levels}")
        return upper_v

    @field_validator("SMTP_FROM_EMAIL")
    @classmethod
    def validate_email_format(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and "@" not in v:
            raise ValueError("SMTP_FROM_EMAIL must be a valid email containing '@'")
        return v

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

settings = Settings()
