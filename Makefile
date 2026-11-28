.PHONY: up down sync lint typecheck test check
up:
	docker compose up -d --wait
down:
	docker compose down
sync:
	uv sync --locked
lint: sync
	uv run --no-sync ruff check .
	uv run --no-sync ruff format --check .
typecheck: sync
	uv run --no-sync mypy
test: sync
	uv run --no-sync pytest
check: lint typecheck test
