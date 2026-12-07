"""Jinja2 filters used by report templates."""

from __future__ import annotations

from datetime import datetime, timezone


def nl_number(value: float | int | None, decimals: int = 2) -> str:
    """Format numbers with Dutch separators."""
    if value is None:
        return ""
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def empty_if_none(value: object) -> object:
    """Normalize None to an empty string for template safety."""
    return "" if value is None else value


def format_date(value: object, fmt: str = "%d-%m-%Y") -> str:
    """Format ArcGIS epoch milliseconds as local date."""
    if value is None or value == "":
        return datetime.now().strftime(fmt)

    try:
        dt_utc = datetime.fromtimestamp(int(value) / 1000, tz=timezone.utc)
        dt_local = dt_utc.astimezone()
        return dt_local.strftime(fmt)
    except (ValueError, TypeError, OverflowError):
        return str(value)


def checked(value: object, check_value: object, position: str = "prefix") -> str:
    """Render checkbox glyphs in templates."""
    checkbox = "☑" if str(check_value) == str(value) else "☐"
    rendered_value = "" if check_value is None else str(check_value)
    placement = str(position).lower()

    if placement == "postfix":
        return f"{rendered_value} {checkbox}"

    return f"{checkbox} {rendered_value}"
