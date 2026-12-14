"""The C# type tables of the runtime (`bhom_schema/_support/clr_types.py`): the default C# type of each Python type, and the C# types it can stand for.

py2cs runs on a plain Python in the workflows, with neither pydantic nor bhom_schema installed, so the file is loaded by its path rather than imported.
It is the one copy of the tables, shared by py2cs, the runtime and the tests.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType
from typing import TYPE_CHECKING

# The file in the same checkout as this package: .ci/generation/py2cs is three folders below the repository root
CLR_TYPES_FILE = Path(__file__).resolve().parents[3] / "src" / "bhom_schema" / "_support" / "clr_types.py"
MODULE_NAME = "py2cs._clr_types"

def load_clr_types() -> ModuleType:
    """Loads `clr_types.py` of the runtime from its file, once, and returns it."""
    if MODULE_NAME in sys.modules:
        return sys.modules[MODULE_NAME]

    spec = importlib.util.spec_from_file_location(MODULE_NAME, CLR_TYPES_FILE)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {CLR_TYPES_FILE}")

    module = importlib.util.module_from_spec(spec)
    sys.modules[MODULE_NAME] = module
    spec.loader.exec_module(module)
    return module

if TYPE_CHECKING:
    from bhom_schema._support import clr_types
else:
    clr_types = load_clr_types()
