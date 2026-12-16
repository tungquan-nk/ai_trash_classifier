"""Classification history CRUD, filtering, summary, and ownership tests."""

from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.database import Base, create_db_engine, get_db
from app.main import app
from app.models.history import ClassificationHistory


@pytest.fixture(autouse=True)
def stub_classifier_lifespan(monkeypatch):
    """Avoid loading the real PyTorch checkpoint during history tests."""
    from app.services.classifier import classifier_service

    monkeypatch.setattr(classifier_service, "load", lambda: None)
    monkeypatch.setattr(classifier_service, "cleanup", lambda: None)


@pytest.fixture
def history_env(tmp_path: Path):
    db_path = tmp_path / "history_test.db"
    engine = create_db_engine(f"sqlite:///{db_path.as_posix()}")
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as client:
            yield client, TestingSessionLocal
    finally:
        app.dependency_overrides.pop(get_db, None)
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


def register_and_get_headers(client: TestClient, email: str, full_name: str = "User") -> tuple[dict[str, str], int]:
    res = client.post(
        "/api/auth/register",
        json={"email": email, "password": "password123", "full_name": full_name},
    )
    assert res.status_code == 201
    body = res.json()
    return {"Authorization": f"Bearer {body['access_token']}"}, body["user"]["id"]


def test_history_endpoints_require_authentication(history_env) -> None:
    client, _ = history_env
    assert client.get("/api/history").status_code == 401
    assert client.get("/api/history/summary").status_code == 401
    assert (
        client.post(
            "/api/history",
            json={"label": "plastic", "confidence": 0.9, "quantity": 1, "unit": "item"},
        ).status_code
        == 401
    )
    assert client.delete("/api/history/1").status_code == 401


def test_create_history_computes_canonical_estimated_value_and_returns_201(history_env) -> None:
    client, _ = history_env
    headers, user_id = register_and_get_headers(client, "alice@example.com")

    # Without estimated_value -> computed by server (4 * 500 = 2000)
    res1 = client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "plastic",
            "confidence": 0.95,
            "quantity": 4,
            "unit": "item",
            "filename": "bottle.jpg",
            "note": "Chai nhựa PET",
        },
    )
    assert res1.status_code == 201
    item1 = res1.json()
    assert item1["user_id"] == user_id
    assert item1["label"] == "plastic"
    assert item1["confidence"] == pytest.approx(0.95)
    assert item1["quantity"] == pytest.approx(4.0)
    assert item1["unit"] == "item"
    assert item1["estimated_value"] == 2000
    assert item1["recyclable"] is True
    assert item1["filename"] == "bottle.jpg"
    assert item1["note"] == "Chai nhựa PET"
    assert item1["created_at"].endswith("Z")

    # With tampered estimated_value -> server enforces canonical pricing (trash = 0)
    res2 = client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "trash",
            "confidence": 0.88,
            "quantity": 2.0,
            "unit": "kg",
            "estimated_value": 999999,
        },
    )
    assert res2.status_code == 201
    item2 = res2.json()
    assert item2["estimated_value"] == 0
    assert item2["recyclable"] is False


@pytest.mark.parametrize(
    "bad_payload",
    [
        {"label": "plastic", "confidence": 0.9, "quantity": 0, "unit": "item"},
        {"label": "plastic", "confidence": 0.9, "quantity": -1.5, "unit": "kg"},
        {"label": "plastic", "confidence": 0.9, "quantity": 2, "unit": "gram"},
        {"label": "plastic", "confidence": 0.9, "quantity": 2, "unit": "bottle"},
        {"label": "organic", "confidence": 0.9, "quantity": 2, "unit": "kg"},
        {"label": "plastic", "confidence": 1.5, "quantity": 2, "unit": "item"},
        {"label": "plastic", "confidence": -0.1, "quantity": 2, "unit": "item"},
        {"label": "plastic", "confidence": 0.9, "quantity": 2, "unit": "item", "estimated_value": -10},
        {"label": "plastic", "confidence": 0.9, "unit": "item"},
        {"label": "metal", "confidence": 0.9, "quantity": 1e20, "unit": "kg"},
        {"label": "metal", "confidence": 0.9, "quantity": 1_000_001, "unit": "kg"},
        {"label": "plastic", "confidence": 0.9, "quantity": True, "unit": "item"},
        {"label": "plastic", "confidence": True, "quantity": 2, "unit": "item"},
    ],
)
def test_create_history_validates_quantity_unit_label_and_confidence(
    history_env, bad_payload: dict
) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "validator@example.com")

    res = client.post("/api/history", headers=headers, json=bad_payload)
    assert res.status_code == 422
    assert res.json() == {"detail": "Request is missing required fields or is malformed."}


def test_list_history_filters_by_period_waste_type_search_and_paginates(history_env) -> None:
    client, SessionLocal = history_env
    headers, user_id = register_and_get_headers(client, "filter@example.com")
    now = datetime.now(timezone.utc).replace(tzinfo=None)

    with SessionLocal() as db:
        db.add_all(
            [
                ClassificationHistory(
                    user_id=user_id,
                    label="plastic",
                    confidence=0.95,
                    quantity=2,
                    unit="item",
                    estimated_value=1000,
                    filename="pet_bottle.jpg",
                    note="Chai nuoc",
                    created_at=now - timedelta(days=2),  # within week
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="metal",
                    confidence=0.90,
                    quantity=1,
                    unit="kg",
                    estimated_value=22000,
                    filename="soda_can.jpg",
                    note="Lon bia",
                    created_at=now - timedelta(days=15),  # within month, outside week
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="cardboard",
                    confidence=0.85,
                    quantity=2,
                    unit="kg",
                    estimated_value=7000,
                    filename="box_delivery.jpg",
                    note="Thung Shopee",
                    created_at=now - timedelta(days=120),  # within year, outside month
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="paper",
                    confidence=0.80,
                    quantity=3,
                    unit="kg",
                    estimated_value=9000,
                    filename="old_book.jpg",
                    note="Sach cu",
                    created_at=now - timedelta(days=400),  # outside year, only in all
                ),
            ]
        )
        db.commit()

    # Period filtering
    r_week = client.get("/api/history?period=week", headers=headers)
    assert r_week.status_code == 200
    assert [i["label"] for i in r_week.json()["items"]] == ["plastic"]
    assert r_week.json()["total"] == 1

    r_month = client.get("/api/history?period=month", headers=headers)
    assert [i["label"] for i in r_month.json()["items"]] == ["plastic", "metal"]

    r_year = client.get("/api/history?period=year", headers=headers)
    assert [i["label"] for i in r_year.json()["items"]] == ["plastic", "metal", "cardboard"]

    r_all = client.get("/api/history?period=all", headers=headers)
    assert [i["label"] for i in r_all.json()["items"]] == [
        "plastic",
        "metal",
        "cardboard",
        "paper",
    ]

    # waste_type filter
    r_metal = client.get("/api/history?waste_type=metal", headers=headers)
    assert r_metal.status_code == 200
    assert [i["label"] for i in r_metal.json()["items"]] == ["metal"]

    # search filter (case-insensitive across label, filename, note)
    r_search_note = client.get("/api/history?search=SHOPEE", headers=headers)
    assert [i["label"] for i in r_search_note.json()["items"]] == ["cardboard"]

    r_search_filename = client.get("/api/history?search=pet_bot", headers=headers)
    assert [i["label"] for i in r_search_filename.json()["items"]] == ["plastic"]

    r_search_label = client.get("/api/history?search=PAPER", headers=headers)
    assert [i["label"] for i in r_search_label.json()["items"]] == ["paper"]

    # Pagination
    r_page1 = client.get("/api/history?page=1&page_size=2", headers=headers)
    body1 = r_page1.json()
    assert len(body1["items"]) == 2
    assert body1["total"] == 4
    assert body1["page"] == 1
    assert body1["page_size"] == 2
    assert body1["total_pages"] == 2
    assert [i["label"] for i in body1["items"]] == ["plastic", "metal"]

    r_page2 = client.get("/api/history?page=2&page_size=2", headers=headers)
    assert [i["label"] for i in r_page2.json()["items"]] == ["cardboard", "paper"]

    # Invalid period -> 422
    assert client.get("/api/history?period=decade", headers=headers).status_code == 422


def test_history_summary_aggregates_savings_scrap_basket_and_daily_series(history_env) -> None:
    client, SessionLocal = history_env
    headers, user_id = register_and_get_headers(client, "summary@example.com")

    # Empty summary
    empty = client.get("/api/history/summary", headers=headers)
    assert empty.status_code == 200
    assert empty.json() == {
        "period": "all",
        "total_estimated_value": 0,
        "total_sessions": 0,
        "recyclable_sessions": 0,
        "recyclable_rate": 0.0,
        "total_items": 0.0,
        "total_kg": 0.0,
        "scrap_basket": [],
        "daily_series": [],
    }

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    day1 = (now - timedelta(days=2)).replace(hour=10, minute=0, second=0, microsecond=0)
    day2 = (now - timedelta(days=1)).replace(hour=14, minute=0, second=0, microsecond=0)
    old_day = (now - timedelta(days=45)).replace(hour=9, minute=0, second=0, microsecond=0)

    with SessionLocal() as db:
        db.add_all(
            [
                ClassificationHistory(
                    user_id=user_id,
                    label="plastic",
                    confidence=0.95,
                    quantity=5,
                    unit="item",
                    estimated_value=2500,
                    created_at=day1,
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="plastic",
                    confidence=0.92,
                    quantity=1.5,
                    unit="kg",
                    estimated_value=12000,
                    created_at=day2,
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="metal",
                    confidence=0.91,
                    quantity=2,
                    unit="item",
                    estimated_value=2400,
                    created_at=day2,
                ),
                ClassificationHistory(
                    user_id=user_id,
                    label="trash",
                    confidence=0.80,
                    quantity=1,
                    unit="item",
                    estimated_value=0,
                    created_at=day2,
                ),
                # Outside week/month window
                ClassificationHistory(
                    user_id=user_id,
                    label="cardboard",
                    confidence=0.90,
                    quantity=10,
                    unit="kg",
                    estimated_value=35000,
                    created_at=old_day,
                ),
            ]
        )
        db.commit()

    res_week = client.get("/api/history/summary?period=week", headers=headers)
    assert res_week.status_code == 200
    data = res_week.json()
    assert data["period"] == "week"
    assert data["total_estimated_value"] == 16900  # 2500 + 12000 + 2400 + 0
    assert data["total_sessions"] == 4
    assert data["recyclable_sessions"] == 3
    assert data["recyclable_rate"] == pytest.approx(0.75)
    assert data["total_items"] == pytest.approx(8.0)  # 5 + 2 + 1
    assert data["total_kg"] == pytest.approx(1.5)

    # scrap_basket excludes 'trash', sorted by total_estimated_value DESC
    assert data["scrap_basket"] == [
        {
            "label": "plastic",
            "session_count": 2,
            "total_items": 5.0,
            "total_kg": 1.5,
            "total_estimated_value": 14500,
        },
        {
            "label": "metal",
            "session_count": 1,
            "total_items": 2.0,
            "total_kg": 0.0,
            "total_estimated_value": 2400,
        },
    ]

    # daily_series ordered ascending by UTC date
    assert data["daily_series"] == [
        {"date": day1.strftime("%Y-%m-%d"), "estimated_value": 2500, "sessions": 1},
        {"date": day2.strftime("%Y-%m-%d"), "estimated_value": 14400, "sessions": 3},
    ]

    # period=all includes old_day cardboard (35000)
    res_all = client.get("/api/history/summary?period=all", headers=headers)
    assert res_all.json()["total_estimated_value"] == 51900
    assert res_all.json()["scrap_basket"][0]["label"] == "cardboard"


def test_history_is_isolated_per_user_and_delete_enforces_ownership(history_env) -> None:
    client, _ = history_env
    alice_headers, _ = register_and_get_headers(client, "owner@example.com")
    bob_headers, _ = register_and_get_headers(client, "intruder@example.com")

    created = client.post(
        "/api/history",
        headers=alice_headers,
        json={"label": "metal", "confidence": 0.93, "quantity": 3, "unit": "item"},
    )
    assert created.status_code == 201
    record_id = created.json()["id"]

    # Bob cannot see Alice's records or summary
    assert client.get("/api/history", headers=bob_headers).json()["total"] == 0
    assert client.get("/api/history/summary", headers=bob_headers).json()["total_sessions"] == 0

    # Bob cannot delete Alice's record -> 403 Forbidden
    forbidden = client.delete(f"/api/history/{record_id}", headers=bob_headers)
    assert forbidden.status_code == 403
    assert forbidden.json() == {"detail": "Not authorized to delete this history record."}

    # Record still exists for Alice
    assert client.get("/api/history", headers=alice_headers).json()["total"] == 1

    # Alice deletes her own record -> 204 No Content
    deleted = client.delete(f"/api/history/{record_id}", headers=alice_headers)
    assert deleted.status_code == 204
    assert deleted.content == b""

    # Record is gone -> 404 Not Found on repeat delete
    not_found = client.delete(f"/api/history/{record_id}", headers=alice_headers)
    assert not_found.status_code == 404
    assert not_found.json() == {"detail": "History record not found."}

    # Invalid path ID -> 422, negative ID or SQLite int64 overflow ID -> 404
    bad_id = client.delete("/api/history/not-an-int", headers=alice_headers)
    assert bad_id.status_code == 422
    assert bad_id.json() == {"detail": "Request is missing required fields or is malformed."}
    assert client.delete("/api/history/-1", headers=alice_headers).status_code == 404
    assert client.delete("/api/history/0", headers=alice_headers).status_code == 404
    overflow_pos = client.delete(f"/api/history/{10**25}", headers=alice_headers)
    assert overflow_pos.status_code == 404
    assert overflow_pos.json() == {"detail": "History record not found."}
    overflow_neg = client.delete(f"/api/history/{-(10**25)}", headers=alice_headers)
    assert overflow_neg.status_code == 404
    assert overflow_neg.json() == {"detail": "History record not found."}


def test_history_search_escapes_sql_wildcards_and_summary_supports_search_and_waste_type(
    history_env,
) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "wildcard@example.com")

    client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "plastic",
            "confidence": 0.9,
            "quantity": 2,
            "unit": "item",
            "note": "100% recycled bottle",
        },
    )
    client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "metal",
            "confidence": 0.9,
            "quantity": 1,
            "unit": "item",
            "note": "plain can",
        },
    )

    # Searching '%' must only match the note literally containing '%', not all rows
    r_percent = client.get("/api/history", params={"search": "%"}, headers=headers)
    assert r_percent.status_code == 200
    assert [i["label"] for i in r_percent.json()["items"]] == ["plastic"]

    # Searching '_' must match zero rows when none contain literal '_'
    r_underscore = client.get("/api/history", params={"search": "_"}, headers=headers)
    assert r_underscore.status_code == 200
    assert r_underscore.json()["total"] == 0

    # Summary supports waste_type and search filters to stay synced with the table
    r_summary_type = client.get(
        "/api/history/summary", params={"waste_type": "metal"}, headers=headers
    )
    assert r_summary_type.status_code == 200
    assert r_summary_type.json()["total_estimated_value"] == 1200
    assert r_summary_type.json()["total_sessions"] == 1

    r_summary_search = client.get(
        "/api/history/summary", params={"search": "100%"}, headers=headers
    )
    assert r_summary_search.status_code == 200
    assert r_summary_search.json()["total_estimated_value"] == 1000
    assert r_summary_search.json()["total_sessions"] == 1


def test_new_endpoints_document_error_response_schema(history_env) -> None:
    client, _ = history_env
    openapi = client.get("/openapi.json").json()

    expected = [
        ("/api/auth/register", "post", ("409", "422")),
        ("/api/auth/login", "post", ("401", "422")),
        ("/api/auth/me", "get", ("401",)),
        ("/api/history", "post", ("401", "422")),
        ("/api/history", "get", ("401", "422")),
        ("/api/history/summary", "get", ("401", "422")),
        ("/api/history/{history_id}", "delete", ("401", "403", "404", "422")),
    ]
    for path, method, statuses in expected:
        responses = openapi["paths"][path][method]["responses"]
        for status_code in statuses:
            assert responses[status_code]["content"]["application/json"]["schema"]["$ref"].endswith(
                "/ErrorResponse"
            )


def test_search_supports_vietnamese_unicode_and_escapes_like_wildcards(history_env) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "unicode@example.com")

    client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "plastic",
            "confidence": 0.91,
            "quantity": 2,
            "unit": "item",
            "note": "Chai Nhựa PET sạch",
        },
    )
    client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "paper",
            "confidence": 0.88,
            "quantity": 1,
            "unit": "kg",
            "note": "Giấy 100% tái chế",
        },
    )

    # Unicode case-insensitive match (NHỰA -> Nhựa)
    res_unicode = client.get("/api/history", params={"search": "NHỰA"}, headers=headers)
    assert res_unicode.status_code == 200
    assert [item["label"] for item in res_unicode.json()["items"]] == ["plastic"]

    # Wildcard '%' must match literal '%' only, not every row
    res_percent = client.get("/api/history", params={"search": "%"}, headers=headers)
    assert res_percent.status_code == 200
    assert [item["label"] for item in res_percent.json()["items"]] == ["paper"]


def test_history_summary_with_trash_filter_and_pagination_bounds(history_env) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "bounds@example.com")

    client.post(
        "/api/history",
        headers=headers,
        json={"label": "trash", "confidence": 0.85, "quantity": 2, "unit": "item"},
    )
    client.post(
        "/api/history",
        headers=headers,
        json={"label": "glass", "confidence": 0.92, "quantity": 1, "unit": "item"},
    )

    # Filtering summary to trash produces 0 savings and empty scrap_basket
    res_trash = client.get("/api/history/summary?waste_type=trash", headers=headers)
    assert res_trash.status_code == 200
    body = res_trash.json()
    assert body["total_sessions"] == 1
    assert body["recyclable_sessions"] == 0
    assert body["recyclable_rate"] == 0.0
    assert body["total_estimated_value"] == 0
    assert body["scrap_basket"] == []

    # Invalid pagination parameters -> 422
    assert client.get("/api/history?page=0", headers=headers).status_code == 422
    assert client.get("/api/history?page_size=0", headers=headers).status_code == 422
    assert client.get("/api/history?page_size=101", headers=headers).status_code == 422

    # Page beyond total_pages (including huge pages that would overflow SQLite INT64 offset)
    far_page = client.get("/api/history?page=10&page_size=20", headers=headers)
    assert far_page.status_code == 200
    assert far_page.json()["items"] == []
    assert far_page.json()["total"] == 2
    assert far_page.json()["total_pages"] == 1

    huge_page = client.get("/api/history?page=100000000000000000000&page_size=20", headers=headers)
    assert huge_page.status_code == 200
    assert huge_page.json()["items"] == []
    assert huge_page.json()["total"] == 2

    offset_overflow_page = client.get(
        "/api/history?page=500000000000000000&page_size=20", headers=headers
    )
    assert offset_overflow_page.status_code == 200
    assert offset_overflow_page.json()["items"] == []


def test_create_history_strips_whitespace_before_max_length_check(history_env) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "trim@example.com")

    res = client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "plastic",
            "confidence": 0.9,
            "quantity": 1,
            "unit": "item",
            "filename": "  " + ("f" * 255) + "  ",
            "note": "  " + ("n" * 500) + "  ",
        },
    )
    assert res.status_code == 201
    body = res.json()
    assert body["filename"] == "f" * 255
    assert body["note"] == "n" * 500


def test_format_day_with_offset_and_summary_tz_offset_minutes(history_env) -> None:
    from app.core.time_utils import format_day_with_offset

    # 2026-12-06 01:30+07:00 is 2026-12-05 18:30Z
    vn_tz = timezone(timedelta(hours=7))
    aware_dt = datetime(2026, 12, 6, 1, 30, 0, tzinfo=vn_tz)
    assert format_day_with_offset(aware_dt, tz_offset_minutes=0) == "2026-12-05"
    assert format_day_with_offset(aware_dt, tz_offset_minutes=420) == "2026-12-06"
    assert format_day_with_offset(datetime(2026, 12, 5, 18, 30, 0), tz_offset_minutes=420) == "2026-12-06"

    client, SessionLocal = history_env
    headers, user_id = register_and_get_headers(client, "tz@example.com")
    # 18:30 UTC falls on the next calendar day in UTC+7 (01:30 local)
    recent_utc_evening = (datetime.now(timezone.utc) - timedelta(days=1)).replace(
        hour=18, minute=30, second=0, microsecond=0, tzinfo=None
    )
    with SessionLocal() as db:
        db.add(
            ClassificationHistory(
                user_id=user_id,
                label="plastic",
                confidence=0.95,
                quantity=2,
                unit="item",
                estimated_value=1000,
                created_at=recent_utc_evening,
            )
        )
        db.commit()

    r_utc = client.get("/api/history/summary?tz_offset_minutes=0", headers=headers)
    assert r_utc.status_code == 200
    assert r_utc.json()["daily_series"][0]["date"] == recent_utc_evening.strftime("%Y-%m-%d")

    r_vn = client.get("/api/history/summary?tz_offset_minutes=420", headers=headers)
    assert r_vn.status_code == 200
    expected_vn_day = (recent_utc_evening + timedelta(hours=7)).strftime("%Y-%m-%d")
    assert r_vn.json()["daily_series"][0]["date"] == expected_vn_day

    # Out-of-range tz_offset_minutes -> 422
    assert client.get("/api/history/summary?tz_offset_minutes=999", headers=headers).status_code == 422
    assert client.get("/api/history/summary?tz_offset_minutes=-999", headers=headers).status_code == 422


def test_history_summary_daily_series_respects_tz_offset_minutes(history_env) -> None:
    client, SessionLocal = history_env
    headers, user_id = register_and_get_headers(client, "tz@example.com")

    # 2026-12-05T18:30:00Z is 2026-12-06 01:30:00 in UTC+7 (Vietnam)
    late_utc = datetime(2026, 12, 5, 18, 30, 0)
    with SessionLocal() as db:
        db.add(
            ClassificationHistory(
                user_id=user_id,
                label="plastic",
                confidence=0.95,
                quantity=2,
                unit="item",
                estimated_value=1000,
                created_at=late_utc,
            )
        )
        db.commit()

    # Default UTC (offset 0) -> 2026-12-05
    res_utc = client.get("/api/history/summary", headers=headers)
    assert res_utc.status_code == 200
    assert res_utc.json()["daily_series"] == [
        {"date": "2026-12-05", "estimated_value": 1000, "sessions": 1}
    ]

    # Vietnam UTC+7 (offset +420 minutes) -> 2026-12-06
    res_vn = client.get("/api/history/summary", params={"tz_offset_minutes": 420}, headers=headers)
    assert res_vn.status_code == 200
    assert res_vn.json()["daily_series"] == [
        {"date": "2026-12-06", "estimated_value": 1000, "sessions": 1}
    ]

    # Out-of-range tz_offset_minutes -> 422
    assert (
        client.get("/api/history/summary", params={"tz_offset_minutes": 900}, headers=headers).status_code
        == 422
    )
    assert (
        client.get("/api/history/summary", params={"tz_offset_minutes": -800}, headers=headers).status_code
        == 422
    )


def test_cors_and_openapi_error_schemas_for_new_endpoints(history_env) -> None:
    client, _ = history_env

    allowed = client.get("/health", headers={"Origin": "http://localhost:5173"})
    assert allowed.status_code == 200
    assert allowed.headers.get("access-control-allow-origin") == "http://localhost:5173"

    disallowed = client.get("/health", headers={"Origin": "https://evil.example.com"})
    assert disallowed.status_code == 200
    assert "access-control-allow-origin" not in disallowed.headers

    openapi = client.get("/openapi.json").json()
    paths = openapi["paths"]
    for path, method, code in (
        ("/api/auth/register", "post", "409"),
        ("/api/auth/login", "post", "401"),
        ("/api/auth/me", "get", "401"),
        ("/api/history", "post", "401"),
        ("/api/history", "get", "401"),
        ("/api/history/summary", "get", "401"),
        ("/api/history/{history_id}", "delete", "403"),
        ("/api/history/{history_id}", "delete", "404"),
    ):
        schema_ref = paths[path][method]["responses"][code]["content"]["application/json"]["schema"]["$ref"]
        assert schema_ref.endswith("/ErrorResponse")


def test_ten_class_collectible_and_special_non_recyclable_history_rules(history_env) -> None:
    client, _ = history_env
    headers, _ = register_and_get_headers(client, "tenclasses@example.com")

    clothes_res = client.post(
        "/api/history",
        headers=headers,
        json={"label": "clothes", "confidence": 0.91, "quantity": 2, "unit": "kg"},
    )
    assert clothes_res.status_code == 201
    assert clothes_res.json()["recyclable"] is True
    assert clothes_res.json()["estimated_value"] == 10000

    shoes_res = client.post(
        "/api/history",
        headers=headers,
        json={"label": "shoes", "confidence": 0.89, "quantity": 1, "unit": "item"},
    )
    assert shoes_res.status_code == 201
    assert shoes_res.json()["recyclable"] is True
    assert shoes_res.json()["estimated_value"] == 3000

    battery_res = client.post(
        "/api/history",
        headers=headers,
        json={
            "label": "battery",
            "confidence": 0.96,
            "quantity": 4,
            "unit": "item",
            "estimated_value": 99999,
        },
    )
    assert battery_res.status_code == 201
    assert battery_res.json()["recyclable"] is False
    assert battery_res.json()["estimated_value"] == 0

    bio_res = client.post(
        "/api/history",
        headers=headers,
        json={"label": "biological", "confidence": 0.97, "quantity": 1.5, "unit": "kg"},
    )
    assert bio_res.status_code == 201
    assert bio_res.json()["recyclable"] is False
    assert bio_res.json()["estimated_value"] == 0

    summary = client.get("/api/history/summary", headers=headers)
    assert summary.status_code == 200
    body = summary.json()
    assert body["total_sessions"] == 4
    assert body["recyclable_sessions"] == 2
    assert body["recyclable_rate"] == pytest.approx(0.5)
    assert body["total_estimated_value"] == 13000
    assert [item["label"] for item in body["scrap_basket"]] == ["clothes", "shoes"]

    for waste_type in ("clothes", "shoes", "battery", "biological"):
        filtered = client.get(f"/api/history?waste_type={waste_type}", headers=headers)
        assert filtered.status_code == 200
        assert [row["label"] for row in filtered.json()["items"]] == [waste_type]
