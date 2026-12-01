import os
from datetime import timedelta


def _environment_flag(name, default=False):
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def is_production_environment(config=None):
    config = config or {}
    environments = (
        config.get("ENVIRONMENT"),
        config.get("FLASK_ENV"),
        os.environ.get("APP_ENV"),
        os.environ.get("FLASK_ENV"),
    )
    return any(
        str(environment or "").lower() == "production"
        for environment in environments
    ) or _environment_flag("RENDER")


class Config:
    ENVIRONMENT = os.environ.get("APP_ENV", os.environ.get("FLASK_ENV", ""))
    SECRET_KEY = os.environ.get("SECRET_KEY")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///medicare.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = 3600
    SESSION_COOKIE_NAME = "medicare_session"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _environment_flag(
        "SESSION_COOKIE_SECURE", is_production_environment()
    )
    SESSION_REFRESH_EACH_REQUEST = False
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_SECURE = _environment_flag(
        "REMEMBER_COOKIE_SECURE", is_production_environment()
    )
