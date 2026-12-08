"""0.7.0a1 rename: the old import name ``ntu_easy_llm`` still works, warns, and is the very same package."""
from __future__ import annotations

import subprocess
import sys
import textwrap


def _run(code: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-c", textwrap.dedent(code)], capture_output=True, text=True, timeout=60)


def test_old_name_warns_with_deprecation_warning():
    out = _run("""
        import warnings
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            import ntu_easy_llm
        hits = [x for x in w if issubclass(x.category, DeprecationWarning) and "isd_easy_llm_apikey" in str(x.message)]
        assert hits, [str(x.message) for x in w]
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr


def test_old_name_gives_the_same_module_objects():
    out = _run("""
        import warnings, sys
        warnings.simplefilter("ignore", DeprecationWarning)
        import ntu_easy_llm, ntu_easy_llm.adapters.base, ntu_easy_llm.errors
        import isd_easy_llm_apikey, isd_easy_llm_apikey.adapters.base, isd_easy_llm_apikey.errors
        assert ntu_easy_llm is isd_easy_llm_apikey
        assert ntu_easy_llm.adapters.base is isd_easy_llm_apikey.adapters.base
        assert sys.modules["ntu_easy_llm.adapters.base"] is isd_easy_llm_apikey.adapters.base
        assert ntu_easy_llm.errors.ConfigError is isd_easy_llm_apikey.errors.ConfigError
        # the real spec is kept, so relative imports inside the package keep their package
        assert isd_easy_llm_apikey.adapters.base.__spec__.name == "isd_easy_llm_apikey.adapters.base"
        from ntu_easy_llm.adapters import base as b
        assert b is isd_easy_llm_apikey.adapters.base
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr


def test_old_name_registry_is_shared():
    out = _run("""
        import warnings
        warnings.simplefilter("ignore", DeprecationWarning)
        import ntu_easy_llm.adapters.base as old
        import isd_easy_llm_apikey.adapters.base as new
        old.register_adapter("local/shim_test", lambda profile, **kw: None)
        assert "local/shim_test" in new.registered_sources()
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr


def test_from_old_name_import_public_function():
    out = _run("""
        import warnings
        warnings.simplefilter("ignore", DeprecationWarning)
        from ntu_easy_llm import ask_chatgpt
        import isd_easy_llm_apikey
        assert ask_chatgpt is isd_easy_llm_apikey.ask_chatgpt
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr


def test_old_name_import_stays_light():
    out = _run("""
        import sys, warnings
        warnings.simplefilter("ignore", DeprecationWarning)
        import ntu_easy_llm
        heavy = {"openai", "anthropic", "google.genai", "llmop"} & set(sys.modules)
        assert not heavy, heavy
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr


def test_install_is_idempotent():
    out = _run("""
        import sys, warnings
        warnings.simplefilter("ignore", DeprecationWarning)
        import ntu_easy_llm
        from isd_easy_llm_apikey import _compat
        _compat.install("ntu_easy_llm"); _compat.install("ntu_easy_llm")
        n = sum(1 for f in sys.meta_path if isinstance(f, _compat._AliasFinder))
        assert n == 1, n
        print("ok")
    """)
    assert out.returncode == 0 and out.stdout.strip() == "ok", out.stderr
