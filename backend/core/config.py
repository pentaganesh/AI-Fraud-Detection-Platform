from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables.

    Values can come from:
    1. Environment variables
    2. The .env file
    3. Default values defined below
    """

    app_name: str = "AI Fraud Detection Platform"
    app_description: str = (
        "Production-grade API for screening financial transactions "
        "and identifying fraud risk."
    )
    app_version: str = "0.1.0"
    environment: str = "development"
    debug: bool = False

    database_url: str = (
        "postgresql+psycopg://fraud_user:fraud_password"
        "@localhost:5432/fraud_detection"
    )
    # NEW: PostgreSQL connection URL used by SQLAlchemy.

    database_echo: bool = False
    # NEW: When True, SQLAlchemy prints generated SQL statements.

    database_pool_size: int = 5
    # NEW: Number of persistent database connections in the pool.

    database_max_overflow: int = 10
    # NEW: Additional temporary connections allowed above the pool size.

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """
    Return one cached Settings instance.

    Caching avoids repeatedly reading and validating environment variables.
    """
    return Settings()