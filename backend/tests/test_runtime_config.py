"""Runtime configuration safety tests."""

import pytest

from app.core.config import Settings, validate_runtime_settings


def _production_settings(**overrides) -> Settings:
    values = {
        "APP_ENV": "production",
        "APP_DEBUG": False,
        "ALLOW_DEVELOPMENT_DATA": False,
        "DATABASE_URL": "postgresql+psycopg://app_user:strong-db-password@db.example.com:5432/investguide",
        "CORS_ORIGINS": "https://investguide.example.com",
        "JWT_SECRET_KEY": "a-unique-production-signing-secret-with-more-than-32-characters",
        "ADMIN_OWNER_EMAIL": "security@example.com",
        "ADMIN_OWNER_PASSWORD": "a-unique-owner-password-2026",
    }
    values.update(overrides)
    return Settings(**values)


def test_development_settings_do_not_require_production_secrets() -> None:
    validate_runtime_settings(Settings(APP_ENV="development"))


def test_valid_production_settings_are_accepted() -> None:
    validate_runtime_settings(_production_settings())


@pytest.mark.parametrize(
    ("override", "message"),
    [
        ({"APP_DEBUG": True}, "APP_DEBUG must be false"),
        ({"ALLOW_DEVELOPMENT_DATA": True}, "ALLOW_DEVELOPMENT_DATA must be false"),
        ({"JWT_SECRET_KEY": "investguide-development-secret-change-me"}, "JWT_SECRET_KEY"),
        ({"JWT_SECRET_KEY": "too-short"}, "JWT_SECRET_KEY"),
        ({"ADMIN_OWNER_EMAIL": "owner@investguide.local"}, "ADMIN_OWNER_EMAIL"),
        ({"ADMIN_OWNER_PASSWORD": "ChangeMe123!"}, "ADMIN_OWNER_PASSWORD"),
        ({"ADMIN_OWNER_PASSWORD": "short"}, "ADMIN_OWNER_PASSWORD"),
        (
            {"DATABASE_URL": "postgresql+psycopg://investguide_user:investguide_password@localhost:5432/investguide"},
            "DATABASE_URL",
        ),
        ({"CORS_ORIGINS": "https://investguide.example.com,http://localhost:3000"}, "CORS_ORIGINS"),
    ],
)
def test_unsafe_production_settings_are_rejected(override, message) -> None:
    with pytest.raises(ValueError, match=message):
        validate_runtime_settings(_production_settings(**override))
