"""Unit tests for waste unit pricing and recyclability rules."""

from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.pricing import (
    VALID_UNITS,
    VALID_WASTE_LABELS,
    WASTE_UNIT_PRICES,
    calculate_estimated_value,
    is_recyclable,
)


def test_pricing_table_covers_all_ten_model_classes_and_both_units() -> None:
    expected_labels = {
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
    }
    assert set(VALID_WASTE_LABELS) == expected_labels
    assert set(VALID_UNITS) == {"item", "kg"}
    assert set(WASTE_UNIT_PRICES.keys()) == expected_labels
    for label in expected_labels:
        assert set(WASTE_UNIT_PRICES[label].keys()) == {"item", "kg"}


@pytest.mark.parametrize(
    ("label", "unit", "quantity", "expected"),
    [
        ("plastic", "item", 4, 2000),
        ("plastic", "kg", 1.5, 12000),
        ("metal", "item", 3, 3600),
        ("metal", "kg", 0.5, 11000),
        ("cardboard", "item", 2, 2000),
        ("cardboard", "kg", 2.5, 8750),
        ("paper", "item", 5, 2500),
        ("paper", "kg", 0.3, 900),
        ("glass", "item", 3, 3000),
        ("glass", "kg", 1.25, 2500),
        ("clothes", "item", 2, 4000),
        ("clothes", "kg", 1.5, 7500),
        ("shoes", "item", 2, 6000),
        ("shoes", "kg", 1.5, 6000),
        ("battery", "item", 4, 0),
        ("battery", "kg", 1.0, 0),
        ("biological", "item", 3, 0),
        ("biological", "kg", 2.0, 0),
        ("trash", "item", 10, 0),
        ("trash", "kg", 5.0, 0),
    ],
)
def test_calculate_estimated_value_matches_reference_pricing(
    label: str, unit: str, quantity: float, expected: int
) -> None:
    value = calculate_estimated_value(label=label, quantity=quantity, unit=unit)
    assert value == expected
    assert isinstance(value, int)


def test_calculate_estimated_value_rounds_fractional_vnd() -> None:
    # 0.333 kg * 3500 VND/kg = 1165.5 -> rounds half-up to 1166
    assert calculate_estimated_value(label="cardboard", quantity=0.333, unit="kg") == 1166
    # 0.123 kg * 3500 VND/kg = 430.5 -> half-up (431), matching JS Math.round (not banker's 430)
    assert calculate_estimated_value(label="cardboard", quantity=0.123, unit="kg") == 431
    # 0.001 item * 500 VND = 0.5 -> half-up (1), matching JS Math.round (not banker's 0)
    assert calculate_estimated_value(label="plastic", quantity=0.001, unit="item") == 1
    assert isinstance(calculate_estimated_value(label="cardboard", quantity=0.123, unit="kg"), int)


@pytest.mark.parametrize(
    ("label", "expected"),
    [
        ("plastic", True),
        ("metal", True),
        ("cardboard", True),
        ("paper", True),
        ("glass", True),
        ("clothes", True),
        ("shoes", True),
        ("battery", False),
        ("biological", False),
        ("trash", False),
    ],
)
def test_is_recyclable_distinguishes_recyclables_from_trash(label: str, expected: bool) -> None:
    assert is_recyclable(label) is expected


def test_calculate_estimated_value_rejects_unknown_label_or_unit() -> None:
    with pytest.raises(ValueError):
        calculate_estimated_value(label="organic", quantity=1, unit="kg")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="plastic", quantity=1, unit="gram")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="plastic", quantity=0, unit="item")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="plastic", quantity=-2, unit="kg")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="metal", quantity=1_000_001, unit="kg")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="metal", quantity=float("inf"), unit="kg")
    with pytest.raises(ValueError):
        calculate_estimated_value(label="metal", quantity=float("nan"), unit="kg")
