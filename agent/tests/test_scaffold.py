"""Check that the agent scaffold imports without provider SDKs or credentials."""

import importlib


def test_agent_imports() -> None:
    for name in ("worker", "agent", "config_loader", "providers.llm"):
        importlib.import_module(f"agent.src.{name}")
