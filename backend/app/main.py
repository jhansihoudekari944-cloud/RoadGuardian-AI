"""FastAPI application entry point for RoadGuardian AI."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.corridors import router as corridors_router
from app.api.v1.health import router as health_router
from app.core.config import settings
from app.core.database import Base, engine
from app import models  # noqa: F401 - register ORM models before create_all

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "Road safety advisory API for IIT Madras CoERS Hackathon 2027 "
        "(Theme 01: Safer Speeds on Rural Roads and Highways)."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix=settings.api_v1_prefix)
app.include_router(corridors_router, prefix=settings.api_v1_prefix)


@app.get("/", tags=["Root"], summary="API welcome message")
def root() -> dict[str, str]:
    """Provide helpful links for quick local verification."""
    return {
        "message": f"Welcome to {settings.app_name} API",
        "docs": "/docs",
        "health": f"{settings.api_v1_prefix}/health",
    }
