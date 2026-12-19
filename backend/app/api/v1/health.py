"""Health check endpoint for server and database readiness."""

from fastapi import APIRouter

from app.core.config import settings
from app.core.database import check_database_connection

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Check backend and database status")
def health_check() -> dict[str, object]:
    """Return basic service info and SQLite connectivity status."""
    db_connected = check_database_connection()
    return {
        "status": "ok" if db_connected else "degraded",
        "app": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "database_connected": db_connected,
    }
