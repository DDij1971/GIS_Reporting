from __future__ import annotations

from report_gis.filters import checked, format_date, nl_number


def test_nl_number_formats_decimal_separator() -> None:
    assert nl_number(1234.5, 1) == "1.234,5"


def test_checked_prefix_and_postfix() -> None:
    assert checked("A", "A") == "☑ A"
    assert checked("A", "B", position="postfix") == "B ☐"


def test_format_date_fallback_for_invalid_values() -> None:
    assert format_date("invalid") == "invalid"
