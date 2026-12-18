from __future__ import annotations

from report_gis.output_paths import (
    parse_output_file,
    parse_string,
    sanitize_windows_output_filename,
)


def test_parse_string_resolves_values_without_filename_sanitization() -> None:
    context = {"name": "asset: 1?", "count": 0, "enabled": False}
    assert parse_string("{name} / {count} / {enabled}", context) == "asset: 1? / 0 / False"


def test_parse_string_handles_missing_none_and_plain_text() -> None:
    context = {"empty": None, "name": "asset"}
    assert parse_string("{missing} {empty} {name} {name}", context) == "missing empty asset asset"
    assert parse_string("", context) == ""
    assert parse_string("plain text: ?*", context) == "plain text: ?*"


def test_parse_output_file_replaces_known_placeholders() -> None:
    context = {"id": 42, "name": "asset"}
    resolved = parse_output_file(r"C:\\tmp\\report_{id}_{name}.docx", context)
    assert resolved.endswith("report_42_asset.docx")


def test_parse_output_file_keeps_unknown_key_without_braces() -> None:
    context = {"id": 42}
    resolved = parse_output_file(r"C:\\tmp\\report_{missing}_{id}.docx", context)
    assert resolved.endswith("report_missing_42.docx")


def test_parse_output_file_sanitizes_parsed_values() -> None:
    resolved = parse_output_file(r"C:\\tmp\\report_{name}.docx", {"name": "asset:?"})
    assert resolved.endswith("report_asset__.docx")


def test_sanitize_windows_output_filename_replaces_invalid_chars() -> None:
    cleaned = sanitize_windows_output_filename(r"C:\\tmp\\re:po?rt*.docx")
    assert cleaned.endswith("re_po_rt_.docx")
