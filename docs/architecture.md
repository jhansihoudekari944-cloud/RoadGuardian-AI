# RoadGuardian AI — System Architecture

**Event:** IIT Madras CoERS Road Safety Innovation Challenge & Hackathon 2027  
**Theme:** Theme 01 — Safer Speeds on Rural Roads and Highways  
**Stack:** Python 3.10 (FastAPI + SQLAlchemy + SQLite) + React (Vite + Web Speech API)

---

## 1. High-Level Data Flow

```mermaid
flowchart TD
    V["Vehicle / Bus"] --> GPS["GPS Location"]
    V --> SPD["Vehicle Speed & Brake Sensor Input"]
    V --> CAM["Camera / Traffic / Forward Vehicle Input"]
    ENV["Time, Weather & Visibility Context"] --> BE["Python FastAPI Backend"]

    GPS --> BE
    SPD --> BE
    CAM --> BE

    BE --> RIE["Road Information Engine"]

    RIE --> SAE["Speed Advisory Engine"]
    RIE --> CBD["Curve, Breaker & Sudden-Brake Engine"]
    RIE --> BSD["Accident Black-Spot Detection"]
    RIE --> FVE["Forward Vehicle & Safe Distance Engine"]

    SAE --> ADE["Alert Decision & Priority Engine"]
    CBD --> ADE
    BSD --> ADE
    FVE --> ADE

    ADE --> VAS["Voice Alert System (Web Speech API)"]
    ADE --> RD["React Dashboard"]
    ADE --> DB[("SQLite Database")]

    VAS --> DRV["Driver (urgent speed & braking cues)"]
    VAS --> PSG["Passenger (calm safety & seatbelt cues)"]
    RD --> MON["Monitoring, Hotspot Map & Reports"]
    DB --> IA["Low-Cost Road Intervention Advisor"]
    IA --> MON
```

---

## 2. Backend Engine Responsibilities (`backend/app/services/`)

| Planned Module | Responsibility |
| :--- | :--- |
| `road_info_engine.py` | Maps GPS coordinates to road corridor metadata (highway vs. rural single-lane, village/school zone, lighting, signage, weather modifier). |
| `speed_advisory_engine.py` | Compares actual speed vs. context-aware safe speed limit and calculates required speed reduction (`km/h`). |
| `curve_breaker_detector.py` | Detects upcoming sharp curves, speed breakers/humps, and sudden deceleration events, returning hazard-specific precautions. |
| `blackspot_detector.py` | Calculates GPS proximity (Haversine distance) to known accident-prone black-spots and triggers advance warnings. |
| `forward_vehicle_engine.py` | Evaluates forward vehicle speed, relative gap, recommended safe following distance, Time-to-Collision (TTC), and lead-vehicle sudden braking. |
| `alert_decision_engine.py` | Ranks simultaneous alerts (`CRITICAL` → `WARNING` → `ADVISORY`) and outputs tailored **Driver** and **Passenger** messages + precaution checklists. |
| `infrastructure_advisor.py` | Analyzes repeated overspeed/sudden-brake locations to suggest low-cost Theme 1 interventions (rumble strips, reflective chevrons, solar blinkers, signage). |
| `trip_simulator.py` | Generates realistic rural bus/car demo trips so every hazard scenario can be tested safely without live hardware. |
| `vision_adapter.py` | Clean plug-in interface reserved for optional future camera/dashcam vehicle detection. |

---

## 3. Core Physics Formulas (Planned for Phase 4)

### Safe Following / Stopping Distance
$$\text{Safe Distance (m)} = d_{\text{reaction}} + d_{\text{braking}}$$

Where:
- $v$ = vehicle speed in $\text{m/s}$ ($v = \text{km/h} \div 3.6$)
- $d_{\text{reaction}} = v \times t_r$ (typical reaction time $t_r$: ~1.5 s baseline, higher at night/fatigue)
- $d_{\text{braking}} = \frac{v^2}{2 \mu g}$ (where $g = 9.81\,\text{m/s}^2$ and friction coefficient $\mu$ decreases on wet/gravel roads and heavier buses)

### Time-to-Collision (TTC)
When following a slower vehicle ($v_{\text{ego}} > v_{\text{lead}}$):
$$\text{TTC (s)} = \frac{\text{gap (m)}}{v_{\text{ego}} - v_{\text{lead}}}$$

*(If the forward vehicle is moving at the same speed or faster, immediate closing risk is low—only safe spacing buffer applies.)*

---

## 4. MVP Scope vs. Optional Future Upgrade

- **MVP (Phases 2–6):** Uses simulated/input telemetry for GPS, speed, brake rate, and forward-vehicle distance/speed so the math, dual-audience alerts, voice system, and dashboard work reliably with minimal packages.
- **Optional Camera Phase (Phase 7):** Plug a recorded dashcam video or webcam feed into `vision_adapter.py` (with explicit user approval before installing OpenCV/ML libraries). Note: monocular cameras have limited depth accuracy without calibration, so calibrated/simulated inputs remain the reliable baseline.

---

## 5. Dual-Audience Output Design

| Audience | Goal | Example Output |
| :--- | :--- | :--- |
| **Driver** | Short, urgent, actionable | *"Sharp curve 150 m ahead. Current speed 72 km/h. Reduce to 45 km/h before entering."* |
| **Passenger** | Calm, reassuring awareness | *"Approaching a sharp curve zone. Please remain seated and keep your seatbelt fastened."* |
