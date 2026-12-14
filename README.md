# Dhwani

AI voice receptionist for clinics in English, Hindi and Kannada.
Phase 0 scaffold only; runtime features are pending.

## Setup

Requires Python 3.12+, uv, GNU Make and a running Docker Engine with Compose v2.
Run `uv sync --locked`, `make up`, `make test`, `make lint`, and `make typecheck`.
Install hooks with `uv run pre-commit install`. Stop Postgres with `make down`;
its named volume persists.

Checks run locally; this repository does not use GitHub Actions. With Postgres
running, use `make check` to run lint, formatting, strict type checks and tests
before committing or pushing.

Windows without Make: run `docker compose up -d --wait`, `uv sync --locked`,
`uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`,
`uv run mypy`, and `docker compose down` directly.

Copy `.env.example` to `.env` before runtime implementation. No provider accounts,
keys or phone number are needed yet. Compose credentials are for local development.

If Windows blocks port 5432, set `POSTGRES_PORT=55432` in `.env` and use
port 55432 in `DATABASE_URL` as well. The container still uses port 5432.

Directories: backend (API), agent (voice), evals (simulation), dashboard (Phase 8),
scripts and docs. PLAN.md, DESIGN.md and AGENTS.md are local owner-managed files
ignored by Git.

Phase 1 adds models, migrations, demo clinic data, availability and booking services,
tool endpoints, service authentication and concurrency tests.
