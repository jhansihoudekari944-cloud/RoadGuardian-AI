"""Idempotent seed script to populate SQLite with representative demo data."""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = PROJECT_ROOT / "backend"
SEED_FILE = Path(__file__).resolve().parent / "sample_corridors.json"

# Allow running this script directly from either project root or backend/.
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.database import Base, SessionLocal, engine  # noqa: E402
from app.models import AlertEvent, HazardZone, RoadCorridor, Trip  # noqa: E402


def seed_database() -> None:
    """Create tables (if missing) and insert demo records without duplicating."""
    Base.metadata.create_all(bind=engine)
    payload = json.loads(SEED_FILE.read_text(encoding="utf-8"))
    data_source = payload.get("data_source", "simulated_demo")

    db = SessionLocal()
    created_corridors = 0
    created_hazards = 0
    created_trips = 0

    try:
        corridor_by_code: dict[str, RoadCorridor] = {}

        for item in payload["corridors"]:
            corridor = (
                db.query(RoadCorridor)
                .filter(RoadCorridor.code == item["code"])
                .first()
            )
            if corridor is None:
                corridor = RoadCorridor(
                    code=item["code"],
                    name=item["name"],
                    road_type=item["road_type"],
                    base_speed_limit_kmh=item["base_speed_limit_kmh"],
                    bus_speed_limit_kmh=item["bus_speed_limit_kmh"],
                    lighting_quality=item["lighting_quality"],
                    signage_quality=item["signage_quality"],
                    surface_type=item["surface_type"],
                    data_source=data_source,
                )
                db.add(corridor)
                db.flush()
                created_corridors += 1

            corridor_by_code[corridor.code] = corridor

            for hz in item.get("hazards", []):
                existing_hz = (
                    db.query(HazardZone)
                    .filter(HazardZone.code == hz["code"])
                    .first()
                )
                if existing_hz is None:
                    db.add(
                        HazardZone(
                            corridor_id=corridor.id,
                            code=hz["code"],
                            name=hz["name"],
                            hazard_type=hz["hazard_type"],
                            latitude=hz["latitude"],
                            longitude=hz["longitude"],
                            trigger_radius_m=hz["trigger_radius_m"],
                            recommended_safe_speed_kmh=hz["recommended_safe_speed_kmh"],
                            severity=hz["severity"],
                            has_signage=hz["has_signage"],
                            night_visibility=hz["night_visibility"],
                            historical_incidents=hz["historical_incidents"],
                            description=hz["description"],
                            recommended_intervention=hz["recommended_intervention"],
                        )
                    )
                    created_hazards += 1

        for trip_item in payload.get("sample_trips", []):
            existing_trip = (
                db.query(Trip)
                .filter(Trip.trip_code == trip_item["trip_code"])
                .first()
            )
            if existing_trip is None:
                corridor = corridor_by_code.get(trip_item["corridor_code"])
                alerts_data = trip_item.get("alerts", [])
                trip = Trip(
                    trip_code=trip_item["trip_code"],
                    corridor_id=corridor.id if corridor else None,
                    vehicle_label=trip_item["vehicle_label"],
                    vehicle_type=trip_item["vehicle_type"],
                    safety_score=trip_item["safety_score"],
                    total_alerts=len(alerts_data),
                    status=trip_item["status"],
                )
                db.add(trip)
                db.flush()
                created_trips += 1

                for alert in alerts_data:
                    db.add(
                        AlertEvent(
                            trip_id=trip.id,
                            hazard_code=alert.get("hazard_code"),
                            alert_type=alert["alert_type"],
                            severity=alert["severity"],
                            current_speed_kmh=alert["current_speed_kmh"],
                            safe_speed_kmh=alert["safe_speed_kmh"],
                            forward_gap_m=alert.get("forward_gap_m"),
                            recommended_gap_m=alert.get("recommended_gap_m"),
                            driver_message=alert["driver_message"],
                            passenger_message=alert["passenger_message"],
                            latitude=alert.get("latitude"),
                            longitude=alert.get("longitude"),
                        )
                    )

        db.commit()
        print(
            f"Seed complete — added {created_corridors} corridors, "
            f"{created_hazards} hazard zones, {created_trips} sample trips."
        )
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
