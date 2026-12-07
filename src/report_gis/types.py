"""Typed contracts shared across rendering and adapters."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class RenderResult:
    """Standardized render outcome for FME and tests."""

    status: str
    docx_path: str = ""
    pdf_path: str = ""
    error_type: str = ""
    message: str = ""
    traceback: str = ""

    def to_feature_attributes(self) -> dict[str, Any]:
        """Map result fields to stable FME feature attribute names."""
        return {
            "render_status": self.status,
            "render_error_type": self.error_type,
            "render_error_message": self.message,
            "docx_path": self.docx_path,
            "pdf_path": self.pdf_path,
        }

    def to_dict(self) -> dict[str, Any]:
        """Serialize to dict for JSON storage on feature attributes."""
        data = {
            "status": self.status,
            "docx_path": self.docx_path,
            "pdf_path": self.pdf_path,
        }
        if self.error_type:
            data["type"] = self.error_type
        if self.message:
            data["message"] = self.message
        if self.traceback:
            data["traceback"] = self.traceback
        return data
