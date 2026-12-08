"""Old import name support: ``ntu_easy_llm.X`` is the very same module object as ``isd_easy_llm_apikey.X``.

The package was renamed from ``ntu_easy_llm`` to ``isd_easy_llm_apikey`` in 0.7.0a1. The tiny
``ntu_easy_llm`` package that still ships calls :func:`install`, which puts a finder at the front of
``sys.meta_path``. The finder answers every ``ntu_easy_llm.<sub>`` import with the module that
``import isd_easy_llm_apikey.<sub>`` gives, so there is one adapter registry and one set of
exception classes, whichever name was used. (Only aliasing ``sys.modules["ntu_easy_llm"]`` is not
enough: ``import ntu_easy_llm.agent`` would then load ``agent.py`` a second time.)
"""
from __future__ import annotations

import importlib
import importlib.abc
import importlib.util
import sys
from types import ModuleType
from typing import Optional, Sequence

NEW_NAME = "isd_easy_llm_apikey"


class _AliasFinder(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    """Maps ``<old>`` / ``<old>.<sub>`` to ``isd_easy_llm_apikey`` / ``isd_easy_llm_apikey.<sub>``."""

    def __init__(self, old_name: str, new_name: str = NEW_NAME) -> None:
        self.old_name = old_name
        self.new_name = new_name
        self._specs: dict = {}

    def _target(self, fullname: str) -> Optional[str]:
        if fullname == self.old_name:
            return self.new_name
        if fullname.startswith(self.old_name + "."):
            return self.new_name + fullname[len(self.old_name):]
        return None

    def find_spec(self, fullname: str, path: Optional[Sequence[str]] = None, target: Optional[ModuleType] = None):
        new = self._target(fullname)
        if new is None:
            return None
        if importlib.util.find_spec(new) is None:
            return None
        return importlib.util.spec_from_loader(fullname, self)

    def create_module(self, spec):
        module = importlib.import_module(self._target(spec.name))
        # the import system overwrites __spec__ on the object we return; keep the real one to put back
        self._specs[spec.name] = module.__spec__
        return module

    def exec_module(self, module: ModuleType) -> None:
        # nothing to run: the module is already loaded under its new name. Put back its real spec
        # (importlib replaced it with the alias spec) so relative imports keep working.
        for alias, real in list(self._specs.items()):
            if real is not None and real.name == module.__name__:
                module.__spec__ = real
                del self._specs[alias]


_installed: dict = {}


def install(old_name: str) -> None:
    """Make ``old_name`` and every ``old_name.<sub>`` resolve to this package (idempotent)."""
    if old_name in _installed:
        return
    finder = _AliasFinder(old_name)
    _installed[old_name] = finder
    sys.meta_path.insert(0, finder)
