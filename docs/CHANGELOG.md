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
