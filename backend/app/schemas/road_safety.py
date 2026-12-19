"""Pydantic schemas for road corridors and hazard zones."""

from pydantic import BaseModel, ConfigDict


class HazardZoneOut(BaseModel):
    """Read schema for an accident black-spot, sharp curve, or speed breaker."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    corridor_id: int
    code: str
    name: str
    hazard_type: str
    latitude: float
    longitude: float
    trigger_radius_m: float
    recommended_safe_speed_kmh: float
    severity: str
    has_signage: bool
    night_visibility: str
    historical_incidents: int
    description: str
    recommended_intervention: str


class RoadCorridorOut(BaseModel):
    """Read schema for a monitored road corridor."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    name: str
    road_type: str
    base_speed_limit_kmh: float
    bus_speed_limit_kmh: float
    lighting_quality: str
    signage_quality: str
    surface_type: str
    data_source: str
    hazards: list[HazardZoneOut] = []
