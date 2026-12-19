"""Read endpoints for road corridors and mapped hazard zones."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session, selectinload

from app.core.database import get_db
from app.models.road_safety import HazardZone, RoadCorridor
from app.schemas.road_safety import HazardZoneOut, RoadCorridorOut

router = APIRouter(tags=["Corridors & Hazards"])


@router.get("/corridors", response_model=list[RoadCorridorOut], summary="List monitored road corridors")
def list_corridors(db: Session = Depends(get_db)) -> list[RoadCorridor]:
    """Return all monitored corridors along with their mapped hazard zones."""
    return (
        db.query(RoadCorridor)
        .options(selectinload(RoadCorridor.hazards))
        .order_by(RoadCorridor.id)
        .all()
    )


@router.get("/hazards", response_model=list[HazardZoneOut], summary="List road hazard zones")
def list_hazards(
    hazard_type: str | None = Query(
        default=None,
        description="Optional filter: black_spot, sharp_curve, or speed_breaker",
    ),
    db: Session = Depends(get_db),
) -> list[HazardZone]:
    """Return mapped accident black-spots, sharp curves, and speed breakers."""
    query = db.query(HazardZone)
    if hazard_type:
        query = query.filter(HazardZone.hazard_type == hazard_type)
    return query.order_by(HazardZone.id).all()
