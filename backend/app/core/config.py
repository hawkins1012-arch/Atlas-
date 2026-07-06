"""
Atlas application configuration.

Centralizes environment-driven settings for the backend.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


Environment = Literal["development", "test", "production"]


class Settings(BaseSettings):
    """Runtime settings for the Atlas backend."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "Atlas"
    app_version: str = "1.3.0"
    api_version: str = "v1"
    environment: Environment = "development"
    debug: bool = False

    database_url: str = Field(
        default="postgresql+psycopg://atlas:atlas@localhost:5432/atlas",
        description="SQLAlchemy database URL.",
    )

    redis_url: str = "redis://localhost:6379/0"

    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "atlas"
    minio_secret_key: str = "atlas-password"
    minio_secure: bool = False
    minio_bucket_documents: str = "atlas-documents"

    secret_key: str = "development-only-change-me"
    access_token_expire_minutes: int = 60

    cors_allowed_origins: list[str] = ["http://localhost:3000"]
    cors_allow_credentials: bool = True
    cors_allowed_methods: list[str] = ["*"]
    cors_allowed_headers: list[str] = ["*"]

    max_upload_size_mb: int = 250
    max_upload_files: int = 25

    log_level: str = "INFO"
    json_logs: bool = True

    enable_security_headers: bool = True
    enable_metrics: bool = True
    enable_gzip: bool = True

    request_id_header: str = "X-Request-ID"
    correlation_id_header: str = "X-Correlation-ID"

    git_commit: str = "unknown"
    build_date: str = "unknown"

    @computed_field
    @property
    def max_upload_size_bytes(self) -> int:
        """Maximum upload size converted to bytes."""
        return self.max_upload_size_mb * 1024 * 1024

    @property
    def is_production(self) -> bool:
        """Return true when running in production mode."""
        return self.environment == "production"

    def validate_production_safety(self) -> None:
        """Validate settings that must not be left as development defaults."""
        if not self.is_production:
            return

        if self.secret_key == "development-only-change-me":
            raise ValueError("SECRET_KEY must be changed in production.")

        if self.minio_secret_key == "atlas-password":
            raise ValueError("MINIO_SECRET_KEY must be changed in production.")


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    settings = Settings()
    settings.validate_production_safety()
    return settings
