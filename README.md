# Wear-Lab

Independent Health Tracker Proof of Concept (PoC) evaluating **Open Wearables (v0.11.0)** for multi-provider wearable data ingestion, historical backfill depth, data completeness, and API/AI compliance.

## Architecture Overview
- **Aggregation Engine:** Open Wearables (0.11.0, self-hosted via Docker Compose on :8000 / :3000)
- **Wear-Lab BFF API:** Python + FastAPI (:8085) + SQLite evaluation scorecard storage
- **Wear-Lab Frontend:** SvelteKit + TypeScript (:5173)

## Setup
1. Copy .env.example to .env and set OW_API_KEY.
2. Deploy Open Wearables in ./open-wearables (excluded from Git).
3. Start Wear-Lab services via Docker Compose or local dev servers.
