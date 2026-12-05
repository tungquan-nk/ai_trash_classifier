"""Shared UTC datetime helpers for ORM storage and ISO 8601 serialization."""

from datetime import datetime, timedelta, timezone


def utc_now_naive() -> datetime:
    """Return current UTC timestamp without tzinfo for consistent SQLite storage."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def to_utc_datetime(value: datetime) -> datetime:
    """Normalize a naive (assumed UTC) or timezone-aware datetime to UTC."""
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def format_utc_datetime(value: datetime) -> str:
    """Serialize a datetime as an ISO 8601 UTC string ending with 'Z'."""
    return to_utc_datetime(value).isoformat().replace("+00:00", "Z")


def format_utc_date(value: datetime) -> str:
    """Format a timestamp's UTC YYYY-MM-DD calendar date."""
    return format_day_with_offset(value, tz_offset_minutes=0)


def format_day_with_offset(value: datetime, tz_offset_minutes: int = 0) -> str:
    """Format a timestamp's YYYY-MM-DD calendar date shifted by tz_offset_minutes from UTC."""
    shifted = to_utc_datetime(value) + timedelta(minutes=tz_offset_minutes)
    return shifted.strftime("%Y-%m-%d")
