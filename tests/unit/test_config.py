from backend.core.config import Settings, get_settings


def test_default_settings() -> None:
    """
    Verify the default application configuration.
    """
    settings = Settings(_env_file=None)

    assert settings.app_name == "AI Fraud Detection Platform"
    assert settings.app_version == "0.1.0"
    assert settings.environment == "development"
    assert settings.debug is False

    assert settings.database_url == (
        "postgresql+psycopg://fraud_user:fraud_password"
        "@localhost:5432/fraud_detection"
    )
    # NEW: Verify the default PostgreSQL connection URL.

    assert settings.database_echo is False
    assert settings.database_pool_size == 5
    assert settings.database_max_overflow == 10
    # NEW: Verify the default database engine configuration.


def test_settings_are_cached() -> None:
    """
    Verify get_settings returns the same cached instance.
    """
    first_settings = get_settings()
    second_settings = get_settings()

    assert first_settings is second_settings


def test_environment_variables_override_defaults(
    monkeypatch,
) -> None:
    """
    Verify environment variables override default settings.
    """
    monkeypatch.setenv(
        "APP_NAME",
        "Test Fraud Platform",
    )
    monkeypatch.setenv(
        "DEBUG",
        "true",
    )
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql+psycopg://test:test@localhost:5432/test_database",
    )
    monkeypatch.setenv(
        "DATABASE_POOL_SIZE",
        "8",
    )

    settings = Settings(_env_file=None)

    assert settings.app_name == "Test Fraud Platform"
    assert settings.debug is True

    assert settings.database_url == (
        "postgresql+psycopg://test:test@localhost:5432/test_database"
    )
    assert settings.database_pool_size == 8
    # NEW: Verify database settings can be overridden by environment variables.