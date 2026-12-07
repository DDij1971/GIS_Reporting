"""Thin FME PythonCaller wrapper.

This file remains the stable entry point configured in the FME workspace.
All report logic lives in the report_gis package under src/.
"""

from __future__ import annotations

import sys
from pathlib import Path


CURRENT_DIR = Path(__file__).resolve().parent
SRC_DIR = CURRENT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from report_gis.fme_adapter import FeatureProcessor


__all__ = ["FeatureProcessor"]
