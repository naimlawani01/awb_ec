"""
Application configuration settings.
Loads environment variables and provides centralized configuration.
"""
from functools import lru_cache
from typing import List, Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    APP_NAME: str = "AWB Management Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    
    # Database - AWB Editor PostgreSQL (read-only)
    AWB_DATABASE_HOST: str = "localhost"
    AWB_DATABASE_PORT: int = 5432
    AWB_DATABASE_NAME: str = "awb_editor"
    AWB_DATABASE_USER: str = "postgres"
    AWB_DATABASE_PASSWORD: str = ""
    
    # Internal database for users, logs, settings
    INTERNAL_DATABASE_URL: Optional[str] = None
    
    # Security
    SECRET_KEY: str = "change-this-secret-key-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 480  # 8 hours
    ALGORITHM: str = "HS256"
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Email / SMTP (envoi automatique du rapport d'activite)
    SMTP_HOST: str = ""
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_USE_TLS: bool = True  # STARTTLS sur 587 ; ignore si port 465 (SSL implicite)
    REPORT_FROM_EMAIL: str = "info@elite-cargo.net"
    REPORT_FROM_NAME: str = "Elite Cargo"
    REPORT_TO_EMAILS: List[str] = [
        "l.adani@elite-cargo.net",
        "Abdelganijacques@elite-cargo.net",
    ]
    # Jeton secret pour déclencher l'envoi du rapport via un cron externe
    # (Railway Function) sans JWT. Doit être identique côté backend et côté function.
    REPORT_CRON_TOKEN: str = ""
    # Copie cachée (Bcc) des emails de prospection, ex. ["support-it@elite-cargo.net"]
    PROSPECTION_BCC: List[str] = ["support.it@elite-cargo.net"]

    # Resend (API email HTTPS) - recommandé sur Railway (le SMTP sortant y est bloqué).
    # Si RESEND_API_KEY est défini, l'envoi passe par Resend au lieu du SMTP.
    RESEND_API_KEY: str = ""

    @property
    def smtp_configured(self) -> bool:
        return bool(self.SMTP_HOST)

    @property
    def email_configured(self) -> bool:
        return bool(self.RESEND_API_KEY) or self.smtp_configured

    @property
    def awb_database_url(self) -> str:
        """Construct AWB database URL from components."""
        return (
            f"postgresql+psycopg://{self.AWB_DATABASE_USER}:{self.AWB_DATABASE_PASSWORD}"
            f"@{self.AWB_DATABASE_HOST}:{self.AWB_DATABASE_PORT}/{self.AWB_DATABASE_NAME}"
        )
    
    @property
    def awb_database_url_async(self) -> str:
        """Construct async AWB database URL (using psycopg async)."""
        return (
            f"postgresql+psycopg_async://{self.AWB_DATABASE_USER}:{self.AWB_DATABASE_PASSWORD}"
            f"@{self.AWB_DATABASE_HOST}:{self.AWB_DATABASE_PORT}/{self.AWB_DATABASE_NAME}"
        )
    
    @property
    def internal_db_url(self) -> str:
        """Get internal database URL or default to SQLite."""
        if self.INTERNAL_DATABASE_URL:
            return self.INTERNAL_DATABASE_URL
        return "sqlite:///./awb_platform.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


settings = get_settings()

