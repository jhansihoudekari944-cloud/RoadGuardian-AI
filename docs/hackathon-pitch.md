# Hackathon Pitch Outline — IIT Madras CoERS 2027 (Theme 01)

**Theme 01:** Safer Speeds on Rural Roads and Highways  
**Project Name:** RoadGuardian AI

---

## 1. Problem Statement
*(To be refined with cited official MoRTH / CoERS statistics)*
- Rural roads and national highways account for a disproportionate share of road fatalities.
- Over-speeding, poor night visibility, unmarked curves/speed breakers, and inadequate following distance amplify crash severity—especially for buses and heavy vehicles.

## 2. Our Solution
A lightweight, low-cost, software-first speed & hazard advisory platform that:
1. Compares **current speed vs. context-aware safe speed** (adjusting for black-spots, curves, speed breakers, night, and weather).
2. Calculates **forward-vehicle safe following distance** and **Time-to-Collision (TTC)** to prevent rear-end crashes and sudden-brake pile-ups.
3. Speaks concise **Driver** cues and calm **Passenger** safety announcements via browser Web Speech API (zero extra hardware or paid APIs).
4. Feeds trip logs into a **Monitoring Dashboard** that recommends affordable road-safety upgrades (reflective chevrons, rumble strips, solar blinkers, advance signage).

## 3. Planned Demo Walkthrough (Phase 8)
1. Start simulated rural bus trip in normal daylight conditions.
2. Enter an **accident black-spot** while overspeeding → watch & hear Driver + Passenger alerts.
3. Encounter a **speed breaker** and **sharp curve** → show reduction target & precautions.
4. Approach a **slower truck ahead** → show unsafe vs. safe gap and TTC warning.
5. Trigger **sudden brake** event → verify `CRITICAL` alert overrides lower-priority warnings.
6. Switch to **Night + Wet Road** mode → show dynamic safe-speed & distance adjustment.
7. Open **Reports** → display trip safety score & low-cost infrastructure recommendations.

## 4. Limitations & Honest Engineering Notes
- MVP uses simulated/structured telemetry so physics logic and alerts are deterministic and testable.
- Optional camera-based detection can plug into `vision_adapter.py`; single-camera depth estimation requires calibration and has known visibility limits at night/fog.
