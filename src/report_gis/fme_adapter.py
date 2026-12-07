"""FME-facing adapter that keeps PythonCaller stable and thin."""

from __future__ import annotations

import importlib
import json
from typing import Any

try:
    fme = importlib.import_module("fme")
    fmeobjects = importlib.import_module("fmeobjects")
    BaseTransformer = getattr(fme, "BaseTransformer")
except ImportError:  # pragma: no cover - only used outside FME runtime
    fme = None
    fmeobjects = None

    class BaseTransformer:
        """Fallback base class for local static analysis and testing."""

        pass

from .renderer import ReportRenderer


class FeatureProcessor(BaseTransformer):
    """FME PythonCaller entry point with thin orchestration only."""

    def __init__(self) -> None:
        self._logged_init = False

    def has_support_for(self, support_type: int) -> bool:
        if fmeobjects is None:
            return False
        return support_type == fmeobjects.FME_SUPPORT_FEATURE_TABLE_SHIM

    def input(self, feature: Any) -> None:
        if fme is None or fmeobjects is None:
            raise RuntimeError("FeatureProcessor requires FME runtime modules.")

        logger = fmeobjects.FMELogFile()

        template_file = feature.getAttribute("template_file")
        output_file = feature.getAttribute("output_file")
        create_static_map = feature.getAttribute("staticMap.create")

        context_raw = feature.getAttribute("context")
        context = json.loads(context_raw) if context_raw else {}

        if create_static_map in (True, "True"):
            static_map_file = feature.getAttribute("static_map_file")
        else:
            static_map_file = None
        context["static_map"] = static_map_file

        if not self._logged_init:
            shared_resource_data = fme.macroValues.get("FME_SHAREDRESOURCE_DATA", "")
            logger.logMessageString(f"FME_SHAREDRESOURCE_DATA = {shared_resource_data}", fmeobjects.FME_INFORM)
            logger.logMessageString(f"Template file = {template_file}", fmeobjects.FME_INFORM)
            logger.logMessageString(f"Output file = {output_file}", fmeobjects.FME_INFORM)
            logger.logMessageString(f"staticMapFile = {static_map_file}", fmeobjects.FME_INFORM)
            self._logged_init = True

        renderer = ReportRenderer(logger)
        render_result = renderer.render(template_file, output_file, context)

        attrs = render_result.to_feature_attributes()
        for key, value in attrs.items():
            feature.setAttribute(key, value)

        feature.setAttribute("render_result", json.dumps(render_result.to_dict(), ensure_ascii=False))
        self.pyoutput(feature)

    def close(self) -> None:
        pass

    def process_group(self) -> None:
        pass

    def reject_feature(self, feature: Any, code: str, message: str) -> None:
        feature.setAttribute("fme_rejection_code", code)
        feature.setAttribute("fme_rejection_message", message)
        self.pyoutput(feature, output_tag="<Rejected>")
