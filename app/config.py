"""Application configuration.

All settings are read from environment variables so that secrets never live in
source control. See ``.env.example`` for the full list of supported variables.
"""

from __future__ import annotations

import os


def _env_bool(name: str, default: bool = False) -> bool:
    """Parse a boolean-ish environment variable."""
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    """Base configuration shared by every environment."""

    # Security ---------------------------------------------------------------
    # A strong random key is required in production. The development fallback is
    # intentionally obvious so it is never mistaken for a real secret.
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-insecure-change-me")

    # Session cookies
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _env_bool("SESSION_COOKIE_SECURE", False)
    PERMANENT_SESSION_LIFETIME = int(os.getenv("SESSION_LIFETIME_SECONDS", "3600"))

    # Database ---------------------------------------------------------------
    # Defaults to a zero-config SQLite file so the project runs out of the box.
    # Set DATABASE_URL to a mysql:// URL for production.
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///hospital.db")

    # Default administrator seeded on first run (web + CLI login).
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

    # App metadata (used in templates / footer / SEO) ------------------------
    PROJECT_NAME = os.getenv("PROJECT_NAME", "Hospital Management System")
    CONTACT_EMAIL = "aashish@marketdoctorsonline.com"
    SOCIAL_LINKEDIN = "https://in.linkedin.com/in/aashana1012"
    SOCIAL_GITHUB = "https://github.com/aashishbharti04"
    SOCIAL_YOUTUBE = "https://www.youtube.com/@CodeWithAsur"
    SOCIAL_INSTAGRAM = "https://www.instagram.com/asurwave1012?igsh=ZDBlY2NtczJ5cmMw"

    TESTING = False
    DEBUG = False


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = _env_bool("SESSION_COOKIE_SECURE", True)


class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    DATABASE_URL = "sqlite:///:memory:"
    SECRET_KEY = "testing-key"


_CONFIGS = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Resolve a config class by name (falls back to FLASK_ENV, then dev)."""
    name = name or os.getenv("FLASK_ENV", "development")
    return _CONFIGS.get(name, DevelopmentConfig)
