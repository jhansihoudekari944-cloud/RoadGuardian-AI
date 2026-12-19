"""SQLAlchemy ORM models for RoadGuardian AI."""

from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


def _utc_now() -> datetime:
    """Return a timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class RoadCorridor(Base):
    """Represents a monitored rural road, village/school stretch, or highway."""

    __tablename__ = "road_corridors"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(40), unique=True, nullable=False, index=True)
    name = Column(String(120), nullable=False)
    road_type = Column(String(40), nullable=False)  # national_highway, rural_road, village_zone, school_zone
    base_speed_limit_kmh = Column(Float, nullable=False)
    bus_speed_limit_kmh = Column(Float, nullable=False)
    lighting_quality = Column(String(20), nullable=False, default="moderate")  # good, moderate, poor
    signage_quality = Column(String(20), nullable=False, default="moderate")  # good, moderate, poor
    surface_type = Column(String(30), nullable=False, default="asphalt")
    data_source = Column(String(40), nullable=False, default="simulated_demo")
    created_at = Column(DateTime(timezone=True), default=_utc_now, nullable=False)

    hazards = relationship(
        "HazardZone",
        back_populates="corridor",
        cascade="all, delete-orphan",
    )
    trips = relationship("Trip", back_populates="corridor")


class HazardZone(Base):
    """Accident black-spots, sharp curves, and speed breakers along a corridor."""

    __tablename__ = "hazard_zones"

    id = Column(Integer, primary_key=True, index=True)
    corridor_id = Column(Integer, ForeignKey("road_corridors.id"), nullable=False, index=True)
    code = Column(String(40), unique=True, nullable=False, index=True)
    name = Column(String(140), nullable=False)
    hazard_type = Column(String(30), nullable=False, index=True)  # black_spot, sharp_curve, speed_breaker
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    trigger_radius_m = Column(Float, nullable=False, default=200.0)
    recommended_safe_speed_kmh = Column(Float, nullable=False)
    severity = Column(String(20), nullable=False, default="high")  # low, medium, high, critical
    has_signage = Column(Boolean, nullable=False, default=True)
    night_visibility = Column(String(20), nullable=False, default="moderate")  # good, moderate, poor
    historical_incidents = Column(Integer, nullable=False, default=0)
    description = Column(Text, nullable=False, default="")
    recommended_intervention = Column(Text, nullable=False, default="")

    corridor = relationship("RoadCorridor", back_populates="hazards")


class Trip(Base):
    """Tracks a single vehicle or public bus journey for scoring and reports."""

    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)
    trip_code = Column(String(40), unique=True, nullable=False, index=True)
    corridor_id = Column(Integer, ForeignKey("road_corridors.id"), nullable=True, index=True)
    vehicle_label = Column(String(80), nullable=False)
    vehicle_type = Column(String(20), nullable=False, default="bus")  # car, bus, truck
    started_at = Column(DateTime(timezone=True), default=_utc_now, nullable=False)
    safety_score = Column(Float, nullable=False, default=100.0)
    total_alerts = Column(Integer, nullable=False, default=0)
    status = Column(String(20), nullable=False, default="completed")  # active, completed

    corridor = relationship("RoadCorridor", back_populates="trips")
    alerts = relationship(
        "AlertEvent",
        back_populates="trip",
        cascade="all, delete-orphan",
    )


class AlertEvent(Base):
    """Stores triggered safety alerts with dual-audience messages."""

    __tablename__ = "alert_events"

    id = Column(Integer, primary_key=True, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=True, index=True)
    hazard_code = Column(String(40), nullable=True, index=True)
    alert_type = Column(String(40), nullable=False, index=True)
    severity = Column(String(20), nullable=False, index=True)  # advisory, warning, critical
    current_speed_kmh = Column(Float, nullable=False)
    safe_speed_kmh = Column(Float, nullable=False)
    forward_gap_m = Column(Float, nullable=True)
    recommended_gap_m = Column(Float, nullable=True)
    driver_message = Column(Text, nullable=False)
    passenger_message = Column(Text, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), default=_utc_now, nullable=False)

    trip = relationship("Trip", back_populates="alerts")
