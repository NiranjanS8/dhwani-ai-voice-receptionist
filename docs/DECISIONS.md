# Decisions

## 001: Retain specified technology defaults
 (defaults; record any change in `docs/DECISIONS.md`)

| Layer | Default | Notes |
|---|---|---|
| Voice framework | LiveKit Agents (Python) | Handles turn detection, interruptions, SIP |
| Telephony | Twilio (dev) -> Exotel or Twilio India (India DID) | Indian numbers can need KYC; start with Twilio trial or LiveKit-provided options for dev |
| STT | Deepgram (English); Sarvam or equivalent for Hindi/Kannada | Benchmark in Phase 5 |
| LLM | Provider-agnostic: Anthropic (Claude), OpenAI, Google (Gemini) | See section 2.5. Chosen per clinic from the admin panel, with a fallback chain |
| TTS | Cartesia or ElevenLabs (English); Sarvam or ElevenLabs multilingual for Indic | Choose by latency and voice quality |
| Backend | FastAPI, SQLAlchemy 2, Alembic, Pydantic v2 | |
| DB | Postgres 16 | Use `btree_gist` exclusion constraint for slots |
| Cache/queue | Redis (optional) | Only if the scheduler needs it |
| Dashboard | React + Vite + TypeScript + Tailwind + Recharts | |
| Observability | OpenTelemetry traces, structured JSON logs, Langfuse (or similar) for LLM traces | |
| Infra | Docker Compose locally; deploy to Fly.io/Railway/Render + LiveKit Cloud | |
| Validation | Local lint, type-check and tests via `make check` | Owner opted out of GitHub Actions; see decision 006 |


## 002: Foundation scope
Use uv with a shared lockfile and Python 3.12 baseline; strict mypy includes services. Omit optional Redis until needed. No provider SDKs or runtime endpoints yet.

## 003: Naming and specifications
Use Dhwani as the product name; preserve clinicvoice as the database name for consistency with section 6. Owner requested local specs excluded from Git. Clean-clone tests do not depend on them.

## 004: Local infrastructure
Compose uses development-only clinic credentials, loopback binding and persistent named storage. Provider accounts are unnecessary for Phase 0.

## 005: Configurable local Postgres port (2026-12-14)
Windows blocks binding port 5432 on this host. Keep the conventional default,
but allow POSTGRES_PORT to override it. Port 55432 successfully starts a healthy
Postgres container. DATABASE_URL must use the same host port.

## 006: Local validation instead of GitHub Actions (2026-12-14)
The owner requested removal of GitHub Actions. Remove the workflow and retain
the Make targets and pre-commit hooks. Run checks locally before commits or
pushes; future eval smoke checks also run locally when implemented. This
supersedes the plan's hosted-CI requirements. Previous successful CI runs remain
historical evidence, not an ongoing requirement.

AGENTS.md is also local-only at the owner's request, alongside PLAN.md and
DESIGN.md. It remains on disk but is removed from Git tracking; history is retained.
