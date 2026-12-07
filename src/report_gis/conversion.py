"""Document conversion services."""

from __future__ import annotations

import importlib
from pathlib import Path


def convert_docx_to_pdf(docx_path: str) -> str:
    """Convert a DOCX file to PDF and return the resulting PDF path."""
    dxpdf = importlib.import_module("dxpdf")

    resolved_docx = Path(docx_path).resolve()
    pdf_path = resolved_docx.with_suffix(".pdf")

    if not resolved_docx.is_file():
        raise FileNotFoundError(f"DOCX file not found: {resolved_docx}")

    dxpdf.convert_file(str(resolved_docx), str(pdf_path))

    if not pdf_path.is_file():
        raise RuntimeError(f"PDF was not created: {pdf_path}")

    return str(pdf_path)
