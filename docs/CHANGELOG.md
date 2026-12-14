# Changelog

## 2026-11-28 — Phase 0 implementation (exit verification pending)

Added repository/module stubs, persistent agent rules, Postgres 16 Compose,
Make recipes, uv workspace and lockfile, Ruff, strict mypy, pytest import smoke
checks, pre-commit hooks, all section 6 environment variables and sequential CI.
Documented technology decisions and setup. Local specs remain ignored by Git.

Validation: 2 tests pass; Ruff lint and format pass; mypy checks 43 source files.
Docker Engine is stopped and GNU Make is missing, so clean-clone make up/test
is not verified. Hosted CI is configured but has not run. Phase 1 is not started.


## 2026-12-14 — Phase 0 infrastructure verification

Docker now starts Postgres successfully on host port 55432; health check passes.
Added configurable POSTGRES_PORT and documented matching DATABASE_URL changes.
Ruff lint/format pass, strict mypy passes (43 files), and 2 tests pass.
Clean-clone Make verification and hosted CI remain pending; Phase 1 is not started.

## 2026-12-14 — Foundation complete

Both exit criteria are verified by GitHub Actions run 49294844833 on commit
55e4bbf: fresh checkout, locked dependency sync, make lint, make typecheck,
make up && make test, and make down all succeeded.
Local validation also passed: 2 tests, Ruff lint/format, strict mypy (43 files),
and healthy Postgres on host port 55432. No provider credentials are required.

Evidence: https://github.com/NiranjanS8/dhwani-ai-voice-receptionist/actions/runs/49294844833
The domain backend remains unimplemented; no later-phase features were added.

## 2026-12-14 — Local repository workflow

Removed GitHub Actions at the owner's request. Local Make targets and pre-commit
hooks remain the validation path; README and decisions document the replacement.
AGENTS.md is now ignored and removed from tracking while preserved locally.
