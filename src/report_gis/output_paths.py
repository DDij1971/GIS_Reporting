"""Output path parsing and Windows-safe filename handling."""

from __future__ import annotations

from pathlib import PureWindowsPath
from typing import Any, Mapping

from .constants import OUTPUT_FILE_PATTERN, WINDOWS_INVALID_FILENAME_CHARS


def sanitize_windows_output_filename(path_value: str) -> str:
    """Return a Windows-safe path while preserving directories."""
    if not path_value or not path_value.strip():
        raise ValueError("Output path is empty.")

    parsed = PureWindowsPath(path_value)
    filename = parsed.name
    if not filename:
        raise ValueError("Output path does not contain a file name.")

    cleaned_filename = "".join(
        "_" if (char in WINDOWS_INVALID_FILENAME_CHARS or ord(char) < 32) else char
        for char in filename
    ).rstrip(" .")

    if not cleaned_filename:
        raise ValueError("File name is empty after sanitizing invalid characters.")

    return str(parsed.with_name(cleaned_filename))


def parse_string(value: str, context: Mapping[str, Any]) -> str:
    """Resolve placeholders using context values without modifying other text.

    Missing keys and keys with a None value are returned without braces.
    """

    def replace(match: Any) -> str:
        key = match.group(1)
        if key in context and context[key] is not None:
            return str(context[key])
        return key

    return OUTPUT_FILE_PATTERN.sub(replace, value)


def parse_output_file(output_file: str, context: Mapping[str, Any]) -> str:
    """Resolve placeholders in an output path and sanitize its filename."""
    return sanitize_windows_output_filename(parse_string(output_file, context))
