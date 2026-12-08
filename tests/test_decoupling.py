"""0.7.0a1: the package no longer depends on, imports or offers extras for the subscription login packages."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "isd_easy_llm_apikey"
REMOVED_EXTRAS = ("llop", "claude-login", "copilot", "chatgpt", "subscriptions")


def _optional_dependencies() -> dict:
    if sys.version_info >= (3, 11):
        import tomllib
    else:  # pragma: no cover - requires-python is >= 3.11
        pytest.skip("tomllib needs Python 3.11")
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    return data["project"].get("optional-dependencies", {})


def test_no_direct_url_dependencies_and_no_removed_extras():
    extras = _optional_dependencies()
    for name in REMOVED_EXTRAS:
        assert name not in extras, name
    for name, reqs in extras.items():
        for req in reqs:
            assert not re.search(r"@\s*https?:", req), (name, req)
    assert set(extras) == {"dev", "yaml"}


def test_source_never_mentions_login_packages():
    bad = re.compile(r"claude_subscription|github_copilot_login|chatgpt_login")
    hits = [f"{p.relative_to(ROOT).as_posix()}:{i}" for p in SRC.rglob("*.py")
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if bad.search(line)]
    assert hits == []


def test_no_builtin_subscription_adapter():
    from isd_easy_llm_apikey.adapters import base
    assert not [s for s in base._BUILTIN if s.startswith("remote/subscription/")]
    assert not (SRC / "adapters" / "subscription.py").exists()


class _EP:
    def __init__(self, name: str, value: str) -> None:
        self.name, self.value = name, value

    def load(self):
        module, _, attr = self.value.partition(":")
        import importlib
        return getattr(importlib.import_module(module), attr)


def test_legacy_entry_point_group_is_still_read(monkeypatch):
    from importlib import metadata

    from isd_easy_llm_apikey.adapters import base
    assert base.ENTRY_POINT_GROUP == "isd_easy_llm_apikey.adapters"
    assert "ntu_easy_llm.adapters" in base.LEGACY_ENTRY_POINT_GROUPS
    groups = {
        "isd_easy_llm_apikey.adapters": [_EP("remote.api_key.both", "isd_easy_llm_apikey.adapters.fake:from_profile"),
                                         _EP("remote.api_key.newonly", "isd_easy_llm_apikey.adapters.fake:from_profile")],
        "ntu_easy_llm.adapters": [_EP("remote.api_key.both", "old.module:factory"),
                                  _EP("remote.api_key.oldonly", "isd_easy_llm_apikey.adapters.fake:from_profile")],
    }
    monkeypatch.setattr(metadata, "entry_points", lambda group=None, **kw: groups.get(group, []))
    monkeypatch.setattr(base, "_ENTRY_POINTS", None)
    try:
        found = base._entry_points()
        assert {"remote/api_key/both", "remote/api_key/newonly", "remote/api_key/oldonly"} <= set(found)
        assert found["remote/api_key/both"].value.startswith("isd_easy_llm_apikey.")   # the new group wins
        assert "remote/api_key/oldonly" in base.registered_sources()
    finally:
        base._ENTRY_POINTS = None
