"""Rendering pipeline for DOCX and PDF report generation."""

from __future__ import annotations

import traceback
from datetime import datetime
from pathlib import Path
from typing import Any, Mapping

import docxtpl
from docx.section import Section
from docx.shared import Mm
from docxtpl import DocxTemplate, InlineImage
from jinja2 import Environment, StrictUndefined, UndefinedError, select_autoescape
from jinja2.utils import pass_context

from .constants import DEFAULT_IMAGE_WIDTH_MM
from .conversion import convert_docx_to_pdf
from .filters import checked, format_date, nl_number
from .images import ImageProcessor
from .output_paths import parse_output_file
from .types import RenderResult


if not hasattr(Section, "part"):
    Section.part = property(lambda self: self._document_part)


class ReportRenderer:
    """Service that renders a DOCX template and converts it to PDF."""

    def __init__(self, logger: Any) -> None:
        self._logger = logger
        self._image_processor = ImageProcessor()

    def _log(self, message: str) -> None:
        self._logger.logMessageString(str(message), 0)

    @pass_context
    def _image_filter(self, ctx: Mapping[str, Any], image_path: str, width: int | None = None, height: int | None = None) -> Any:
        tpl = ctx.get("_tpl")
        if tpl is None:
            self._log("image_filter: '_tpl' missing in Jinja context")
            return "Image cannot be inserted (_tpl missing)"

        width_mm = Mm(width) if width is not None else Mm(DEFAULT_IMAGE_WIDTH_MM)
        height_mm = Mm(height) if height is not None else None

        is_valid, error_message = self._image_processor.validate_image_path(image_path)
        if not is_valid:
            self._log(error_message)
            return error_message

        upright_path = self._image_processor.get_upright_image_path(Path(str(image_path)), self._log)
        return InlineImage(tpl, str(upright_path), width=width_mm, height=height_mm)

    def _build_environment(self) -> Environment:
        env = Environment(
            undefined=StrictUndefined,
            autoescape=select_autoescape(["html", "xml"]),
            trim_blocks=True,
            lstrip_blocks=True,
            newline_sequence="\n",
            keep_trailing_newline=True,
            cache_size=400,
            auto_reload=True,
            finalize=lambda value: "" if value is None else value,
            enable_async=False,
        )
        env.globals["organisatie"] = "GKB Realisatie bv"
        env.filters["nl_getal"] = nl_number
        env.filters["date"] = format_date
        env.filters["image"] = self._image_filter
        env.filters["checked"] = checked
        return env

    def render(self, template_path: str, output_path: str, context: Mapping[str, Any]) -> RenderResult:
        """Execute render and convert pipeline with stable result contract."""
        resolved_output_file = parse_output_file(output_path, context)
        env = self._build_environment()

        try:
            doc = DocxTemplate(template_path)
            mutable_context = dict(context)
            mutable_context["_tpl"] = doc
            mutable_context["now"] = datetime.now()

            doc.render(mutable_context, jinja_env=env, autoescape=False)
            doc.save(resolved_output_file)
            pdf_path = convert_docx_to_pdf(resolved_output_file)

            self._log(f"pdf_path = {pdf_path}")
            self._log(f"output_path = {output_path}")
            return RenderResult(status="OK", docx_path=resolved_output_file, pdf_path=pdf_path)

        except UndefinedError as exc:
            return RenderResult(status="ERROR", error_type="UndefinedError", message=str(exc))
        except Exception as exc:
            return RenderResult(
                status="ERROR",
                error_type=type(exc).__name__,
                message=str(exc),
                traceback=traceback.format_exc(),
            )
