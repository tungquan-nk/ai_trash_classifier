"""Classification history persistence, filtering, summary aggregation, and ownership checks."""

from collections import defaultdict
from datetime import datetime, timedelta, timezone
import math

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.core.database import SQLITE_MAX_INT64
from app.core.pricing import WasteLabel, calculate_estimated_value, is_recyclable
from app.core.time_utils import format_day_with_offset
from app.models.history import ClassificationHistory
from app.schemas.history import (
    DailySeriesPoint,
    HistoryCreateRequest,
    HistoryItemResponse,
    HistoryListResponse,
    HistoryPeriod,
    HistorySummaryResponse,
    ScrapBasketItem,
)

PERIOD_DAYS: dict[str, int] = {
    "week": 7,
    "month": 30,
    "year": 365,
}


class HistoryNotFoundError(LookupError):
    """Raised when a history record does not exist."""


class HistoryForbiddenError(PermissionError):
    """Raised when a user tries to modify or delete another user's history record."""


def _period_cutoff(period: HistoryPeriod) -> datetime | None:
    days = PERIOD_DAYS.get(period)
    if days is None:
        return None
    now_utc_naive = datetime.now(timezone.utc).replace(tzinfo=None)
    return now_utc_naive - timedelta(days=days)


def _escape_like(term: str) -> str:
    return term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def _build_conditions(
    *,
    user_id: int,
    period: HistoryPeriod,
    waste_type: WasteLabel | None = None,
    search: str | None = None,
) -> list:
    conditions = [ClassificationHistory.user_id == user_id]
    cutoff = _period_cutoff(period)
    if cutoff is not None:
        conditions.append(ClassificationHistory.created_at >= cutoff)
    if waste_type is not None:
        conditions.append(ClassificationHistory.label == waste_type)
    if search is not None and search.strip():
        pattern = f"%{_escape_like(search.strip().lower())}%"
        conditions.append(
            or_(
                func.lower(ClassificationHistory.label).like(pattern, escape="\\"),
                func.lower(ClassificationHistory.filename).like(pattern, escape="\\"),
                func.lower(ClassificationHistory.note).like(pattern, escape="\\"),
            )
        )
    return conditions


def to_history_item_response(row: ClassificationHistory) -> HistoryItemResponse:
    """Convert an ORM history row to the public API schema."""
    return HistoryItemResponse(
        id=row.id,
        user_id=row.user_id,
        label=row.label,  # type: ignore[arg-type]
        confidence=row.confidence,
        quantity=row.quantity,
        unit=row.unit,  # type: ignore[arg-type]
        estimated_value=row.estimated_value,
        recyclable=is_recyclable(row.label),
        filename=row.filename,
        note=row.note,
        created_at=row.created_at,
    )


def create_history(
    db: Session,
    *,
    user_id: int,
    payload: HistoryCreateRequest,
) -> HistoryItemResponse:
    """Persist a new classification history entry using canonical server-side pricing."""
    canonical_value = calculate_estimated_value(
        label=payload.label,
        quantity=payload.quantity,
        unit=payload.unit,
    )
    row = ClassificationHistory(
        user_id=user_id,
        label=payload.label,
        confidence=payload.confidence,
        quantity=payload.quantity,
        unit=payload.unit,
        estimated_value=canonical_value,
        filename=payload.filename,
        note=payload.note,
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return to_history_item_response(row)


def list_history(
    db: Session,
    *,
    user_id: int,
    period: HistoryPeriod = "all",
    waste_type: WasteLabel | None = None,
    search: str | None = None,
    page: int = 1,
    page_size: int = 20,
) -> HistoryListResponse:
    """List paginated classification history entries scoped to the authenticated user."""
    conditions = _build_conditions(
        user_id=user_id,
        period=period,
        waste_type=waste_type,
        search=search,
    )
    total = db.scalar(
        select(func.count()).select_from(ClassificationHistory).where(*conditions)
    ) or 0
    offset = (page - 1) * page_size
    if total == 0 or offset >= total:
        rows: list[ClassificationHistory] = []
    else:
        stmt = (
            select(ClassificationHistory)
            .where(*conditions)
            .order_by(ClassificationHistory.created_at.desc(), ClassificationHistory.id.desc())
            .offset(offset)
            .limit(page_size)
        )
        rows = list(db.scalars(stmt).all())
    total_pages = math.ceil(total / page_size) if total > 0 else 0

    return HistoryListResponse(
        items=[to_history_item_response(row) for row in rows],
        total=int(total),
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


def get_history_summary(
    db: Session,
    *,
    user_id: int,
    period: HistoryPeriod = "all",
    waste_type: WasteLabel | None = None,
    search: str | None = None,
    tz_offset_minutes: int = 0,
) -> HistorySummaryResponse:
    """Compute savings totals, recycling rate, scrap basket breakdown, and daily chart series."""
    conditions = _build_conditions(
        user_id=user_id,
        period=period,
        waste_type=waste_type,
        search=search,
    )
    rows = db.scalars(select(ClassificationHistory).where(*conditions)).all()

    total_estimated_value = 0
    total_sessions = len(rows)
    recyclable_sessions = 0
    total_items = 0.0
    total_kg = 0.0

    basket_acc: dict[str, dict[str, float | int]] = defaultdict(
        lambda: {"session_count": 0, "total_items": 0.0, "total_kg": 0.0, "total_estimated_value": 0}
    )
    daily_acc: dict[str, dict[str, int]] = defaultdict(
        lambda: {"estimated_value": 0, "sessions": 0}
    )

    for row in rows:
        total_estimated_value += row.estimated_value
        if row.unit == "item":
            total_items += row.quantity
        elif row.unit == "kg":
            total_kg += row.quantity

        if is_recyclable(row.label):
            recyclable_sessions += 1
            bucket = basket_acc[row.label]
            bucket["session_count"] = int(bucket["session_count"]) + 1
            bucket["total_estimated_value"] = int(bucket["total_estimated_value"]) + row.estimated_value
            if row.unit == "item":
                bucket["total_items"] = float(bucket["total_items"]) + row.quantity
            elif row.unit == "kg":
                bucket["total_kg"] = float(bucket["total_kg"]) + row.quantity

        day_key = format_day_with_offset(row.created_at, tz_offset_minutes=tz_offset_minutes)
        daily_acc[day_key]["estimated_value"] += row.estimated_value
        daily_acc[day_key]["sessions"] += 1

    recyclable_rate = round(recyclable_sessions / total_sessions, 4) if total_sessions > 0 else 0.0

    scrap_basket = [
        ScrapBasketItem(
            label=label,  # type: ignore[arg-type]
            session_count=int(stats["session_count"]),
            total_items=round(float(stats["total_items"]), 4),
            total_kg=round(float(stats["total_kg"]), 4),
            total_estimated_value=int(stats["total_estimated_value"]),
        )
        for label, stats in sorted(
            basket_acc.items(),
            key=lambda item: (-int(item[1]["total_estimated_value"]), item[0]),
        )
    ]

    daily_series = [
        DailySeriesPoint(
            date=day_key,
            estimated_value=stats["estimated_value"],
            sessions=stats["sessions"],
        )
        for day_key, stats in sorted(daily_acc.items(), key=lambda item: item[0])
    ]

    return HistorySummaryResponse(
        period=period,
        total_estimated_value=total_estimated_value,
        total_sessions=total_sessions,
        recyclable_sessions=recyclable_sessions,
        recyclable_rate=recyclable_rate,
        total_items=round(total_items, 4),
        total_kg=round(total_kg, 4),
        scrap_basket=scrap_basket,
        daily_series=daily_series,
    )


def delete_history(db: Session, *, user_id: int, history_id: int) -> None:
    """Delete a history entry only if it exists and is owned by user_id."""
    if history_id < 1 or history_id > SQLITE_MAX_INT64:
        raise HistoryNotFoundError("History record not found.")
    row = db.get(ClassificationHistory, history_id)
    if row is None:
        raise HistoryNotFoundError("History record not found.")
    if row.user_id != user_id:
        raise HistoryForbiddenError("Not authorized to delete this history record.")
    db.delete(row)
    db.commit()
