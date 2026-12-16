"""Canonical waste categories, recyclability flags, and VND reference unit pricing."""

from decimal import Decimal, ROUND_HALF_UP
import math
from typing import Literal

WasteLabel = Literal[
    "battery",
    "biological",
    "cardboard",
    "clothes",
    "glass",
    "metal",
    "paper",
    "plastic",
    "shoes",
    "trash",
]
QuantityUnit = Literal["item", "kg"]

VALID_WASTE_LABELS: tuple[WasteLabel, ...] = (
    "battery",
    "biological",
    "cardboard",
    "clothes",
    "glass",
    "metal",
    "paper",
    "plastic",
    "shoes",
    "trash",
)
NON_RECYCLABLE_LABELS: frozenset[WasteLabel] = frozenset(
    {"battery", "biological", "trash"}
)
VALID_UNITS: tuple[QuantityUnit, ...] = ("item", "kg")
MAX_QUANTITY: float = 1_000_000.0

# Reference VND pricing aligned with docs/UI_DESIGN_IFML.md and frontend/src/lib/wasteCatalog.ts
WASTE_UNIT_PRICES: dict[str, dict[str, int]] = {
    "plastic": {"item": 500, "kg": 8000},
    "metal": {"item": 1200, "kg": 22000},
    "cardboard": {"item": 1000, "kg": 3500},
    "paper": {"item": 500, "kg": 3000},
    "glass": {"item": 1000, "kg": 2000},
    "clothes": {"item": 2000, "kg": 5000},
    "shoes": {"item": 3000, "kg": 4000},
    "battery": {"item": 0, "kg": 0},
    "biological": {"item": 0, "kg": 0},
    "trash": {"item": 0, "kg": 0},
}


def is_recyclable(label: str) -> bool:
    """Return True when the waste class can be recycled / collected for value."""
    if label not in WASTE_UNIT_PRICES:
        raise ValueError(f"Unsupported waste label: {label}")
    return label not in NON_RECYCLABLE_LABELS


def calculate_estimated_value(label: str, quantity: float, unit: str) -> int:
    """Compute canonical estimated savings in VND rounded to the nearest integer."""
    if label not in WASTE_UNIT_PRICES:
        raise ValueError(f"Unsupported waste label: {label}")
    if unit not in VALID_UNITS:
        raise ValueError(f"Unsupported unit: {unit}")
    if not isinstance(quantity, (int, float)) or isinstance(quantity, bool):
        raise ValueError("Quantity must be a positive finite number.")
    if not math.isfinite(quantity) or quantity <= 0 or quantity > MAX_QUANTITY:
        raise ValueError(f"Quantity must be a finite number in (0, {int(MAX_QUANTITY)}].")

    unit_price = WASTE_UNIT_PRICES[label][unit]
    raw_value = Decimal(str(quantity)) * Decimal(unit_price)
    return int(raw_value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
