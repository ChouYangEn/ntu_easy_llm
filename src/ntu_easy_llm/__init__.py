"""Old name of ``isd_easy_llm_apikey`` (renamed in 0.7.0a1); kept so existing code keeps working.

``import ntu_easy_llm`` (and ``ntu_easy_llm.<sub>``) gives the very same module objects as
``isd_easy_llm_apikey`` (and ``isd_easy_llm_apikey.<sub>``). It warns once with a
``DeprecationWarning``; switch your imports to ``isd_easy_llm_apikey``. Planned for removal in 0.8.
"""
import sys
import warnings

warnings.warn(
    "ntu_easy_llm has been renamed to isd_easy_llm_apikey; import isd_easy_llm_apikey instead "
    "(the old name still works for now and is planned for removal in 0.8)",
    DeprecationWarning,
    stacklevel=2,
)

import isd_easy_llm_apikey  # noqa: E402
from isd_easy_llm_apikey import _compat  # noqa: E402

_compat.install(__name__)
sys.modules[__name__] = isd_easy_llm_apikey
