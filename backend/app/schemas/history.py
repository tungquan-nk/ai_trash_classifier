"""Pydantic schemas for classification history and summary endpoints."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_serializer, field_validator

from app.core.pricing import MAX_QUANTITY, QuantityUnit, WasteLabel
from app.core.time_utils import format_utc_datetime

HistoryPeriod = Literal["week", "month", "year", "all"]


class HistoryCreateRequest(BaseModel):
    """Input payload to persist a classification session."""

    label: WasteLabel
    confidence: float = Field(..., ge=0.0, le=1.0, allow_inf_nan=False)
    quantity: float = Field(..., gt=0.0, le=MAX_QUANTITY, allow_inf_nan=False)
    unit: QuantityUnit
    estimated_value: float | None = Field(default=None, ge=0.0, allow_inf_nan=False)
    filename: str | None = Field(default=None, max_length=255)
    note: str | None = Field(default=None, max_length=500)

    @field_validator("confidence", "quantity", "estimated_value", mode="before")
    @classmethod
    def reject_boolean_numbers(cls, value: object) -> object:
        if isinstance(value, bool):
            raise ValueError("Boolean values are not valid numeric inputs.")
        return value

    @field_validator("filename", "note", mode="before")
    @classmethod
    def strip_optional_text(cls, value: object) -> object:
        if value is None:
            return None
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        return value


class HistoryItemResponse(BaseModel):
    """Serialized classification history entry."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    label: WasteLabel
    confidence: float
    quantity: float
    unit: QuantityUnit
    estimated_value: int
    recyclable: bool
    filename: str | None
    note: str | None
    created_at: datetime

    @field_serializer("created_at")
    def serialize_created_at(self, value: datetime) -> str:
        return format_utc_datetime(value)


class HistoryListResponse(BaseModel):
    """Paginated classification history list."""

    items: list[HistoryItemResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class ScrapBasketItem(BaseModel):
    """Recyclable scrap totals grouped by waste type."""

    label: WasteLabel
    session_count: int
    total_items: float
    total_kg: float
    total_estimated_value: int


class DailySeriesPoint(BaseModel):
    """Per-UTC-day savings and session counts for chart visualization."""

    date: str
    estimated_value: int
    sessions: int


class HistorySummaryResponse(BaseModel):
    """Aggregated savings, recycling rate, scrap basket, and daily chart series."""

    period: HistoryPeriod
    total_estimated_value: int
    total_sessions: int
    recyclable_sessions: int
    recyclable_rate: float
    total_items: float
    total_kg: float
    scrap_basket: list[ScrapBasketItem]
    daily_series: list[DailySeriesPoint]
