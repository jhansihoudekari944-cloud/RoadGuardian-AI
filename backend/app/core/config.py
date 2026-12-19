"""Application configuration using Python's standard library."""

import os
from pathlib import Path

# Resolve paths relative to RoadGuardian-AI/ regardless of where uvicorn starts.
BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = BACKEND_DIR.parent
DEFAULT_DB_PATH = PROJECT_ROOT / "database" / "roadguardian.db"


class Settings:
    """Minimal environment-backed application settings."""

    def __init__(self) -> None:
        self.app_name: str = os.getenv("APP_NAME", "RoadGuardian AI")
        self.app_env: str = os.getenv("APP_ENV", "development")
        self.app_version: str = os.getenv("APP_VERSION", "0.1.0")
        self.api_v1_prefix: str = os.getenv("API_V1_PREFIX", "/api/v1")

        # SQLite needs forward slashes in its URL on Windows.
        default_db_url = f"sqlite:///{DEFAULT_DB_PATH.as_posix()}"
        self.database_url: str = os.getenv("DATABASE_URL", default_db_url)

        raw_origins = os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173,http://127.0.0.1:5173",
        )
        self.cors_origins: list[str] = [
            origin.strip() for origin in raw_origins.split(",") if origin.strip()
        ]


settings = Settings()
