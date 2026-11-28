"""Check that the scaffold can be imported without credentials or services."""

import importlib


def test_backend_imports() -> None:
    for name in ("main", "config", "db", "services.booking", "services.availability"):
        importlib.import_module(f"backend.app.{name}")
