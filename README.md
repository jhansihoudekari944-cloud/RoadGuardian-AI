# RoadGuardian AI

**IIT Madras CoERS Road Safety Innovation Challenge & Hackathon 2027 — Theme 01: Safer Speeds on Rural Roads and Highways**

RoadGuardian AI is a modular **Python (FastAPI) + React (Vite)** road-safety assistant designed for rural roads, national highways, and public buses. It monitors speed, road context, accident black-spots, sharp curves, speed breakers, forward-vehicle distance, and sudden braking to deliver real-time **driver and passenger safety guidance** (visual + browser voice alerts) alongside monitoring reports and low-cost road-safety recommendations.

---

## Core Goals

- Show **current speed vs. recommended safe speed** (and exact reduction needed) near accident-prone black-spots, curves, speed breakers, village/school zones, and poor-visibility night stretches.
- Estimate **forward vehicle speed, safe following distance** (reaction + braking distance), and **Time-to-Collision (TTC)** with actionable precautions.
- Trigger prioritized alerts for **sudden braking, sharp curves, and speed breakers** with **dual-audience messaging**:
  - **Driver:** Short, urgent, distraction-free voice and visual cues.
  - **Passenger:** Calm safety and seatbelt guidance.
- Log repeated violations and risk hotspots to recommend **low-cost infrastructure interventions** (reflective chevron boards, rumble strips, solar blinkers, advance signage).

---

## Project Structure

```text
RoadGuardian-AI/
├── backend/       # FastAPI server, API routes, models, schemas & safety engines
├── database/      # Migrations, seed datasets & local SQLite DB (auto-created later)
├── frontend/      # React + Vite dashboard, live cockpit & Web Speech voice alerts
├── tests/         # Automated backend (pytest) and frontend tests
└── docs/          # Architecture, Windows setup, API reference & hackathon pitch notes
```

See [docs/architecture.md](docs/architecture.md) for the full system diagram, physics formulas, and module map.

---

## Current Progress

- [x] **Phase 0:** Environment inspection (`Python 3.10.0`, `pip 26.1.1`, `Node v24.14.1`, `npm 11.11.0`, `Git 2.51.0`)
- [x] **Phase 1:** Modular folder skeleton & starter documentation
- [ ] **Phase 2:** Backend setup (`venv`, minimal FastAPI + SQLite foundation)
- [ ] **Phase 3:** Database models & rural/highway seed data
- [ ] **Phase 4:** Core safety engines & unit tests
- [ ] **Phase 5:** React + Vite foundation & voice alert service
- [ ] **Phase 6:** Live trip cockpit, analyzer, dashboard, map & reports
- [ ] **Phase 7:** Optional camera/ML upgrade (`vision_adapter.py`)
- [ ] **Phase 8:** Final testing, polish & hackathon demo prep

---

## Documentation

- [Architecture & Safety Engines](docs/architecture.md)
- [Windows Setup Guide](docs/setup-windows.md)
- [API Reference (Draft)](docs/api-reference.md)
- [Hackathon Pitch Outline (Theme 1)](docs/hackathon-pitch.md)
