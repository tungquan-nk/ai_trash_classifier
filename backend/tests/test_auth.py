"""Authentication, bcrypt hashing, and JWT integration tests."""

from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

from fastapi.testclient import TestClient
import jwt
import pytest
from sqlalchemy.orm import sessionmaker

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core import config
from app.core.database import Base, create_db_engine, get_db
from app.core.security import create_access_token, hash_password, verify_password
from app.main import app
from app.models.user import User


@pytest.fixture
def auth_client(tmp_path: Path):
    db_path = tmp_path / "auth_test.db"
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


@pytest.fixture(autouse=True)
def stub_classifier_lifespan(monkeypatch):
    """Avoid loading the real PyTorch checkpoint during auth tests."""
    from app.services.classifier import classifier_service

    monkeypatch.setattr(classifier_service, "load", lambda: None)
    monkeypatch.setattr(classifier_service, "cleanup", lambda: None)


def test_bcrypt_password_hashing_and_verification() -> None:
    hashed = hash_password("MySecurePass123!")
    assert hashed != "MySecurePass123!"
    assert hashed.startswith("$2")
    assert verify_password("MySecurePass123!", hashed) is True
    assert verify_password("WrongPass123!", hashed) is False
    # Passwords exceeding bcrypt's 72-byte limit must not crash verify_password
    assert verify_password("a" * 100, hashed) is False


def test_register_creates_user_with_hashed_password_and_returns_jwt(auth_client) -> None:
    client, SessionLocal = auth_client

    response = client.post(
        "/api/auth/register",
        json={
            "email": "  EcoUser@Example.COM ",
            "password": "password123",
            "full_name": "  Nguyen Van A  ",
        },
    )

    assert response.status_code == 201
    data = response.json()
    assert data["token_type"] == "bearer"
    assert isinstance(data["access_token"], str) and len(data["access_token"]) > 20
    user = data["user"]
    assert user["email"] == "ecouser@example.com"
    assert user["full_name"] == "Nguyen Van A"
    assert isinstance(user["id"], int)
    assert user["created_at"].endswith("Z")
    assert "password" not in user
    assert "password_hash" not in user

    with SessionLocal() as db:
        stored = db.query(User).filter(User.email == "ecouser@example.com").one()
        assert stored.password_hash != "password123"
        assert stored.password_hash.startswith("$2")


def test_register_allows_omitting_full_name(auth_client) -> None:
    client, _ = auth_client

    response = client.post(
        "/api/auth/register",
        json={"email": "minimal@example.com", "password": "password123"},
    )

    assert response.status_code == 201
    assert response.json()["user"]["full_name"] == ""


def test_register_allows_null_full_name(auth_client) -> None:
    client, _ = auth_client

    response = client.post(
        "/api/auth/register",
        json={"email": "nullname@example.com", "password": "password123", "full_name": None},
    )

    assert response.status_code == 201
    assert response.json()["user"]["full_name"] == ""


def test_register_rejects_duplicate_email_case_insensitively(auth_client) -> None:
    client, _ = auth_client
    first = client.post(
        "/api/auth/register",
        json={"email": "dup@example.com", "password": "password123", "full_name": "User 1"},
    )
    assert first.status_code == 201

    second = client.post(
        "/api/auth/register",
        json={"email": "DUP@example.com", "password": "otherpassword", "full_name": "User 2"},
    )
    assert second.status_code == 409
    assert second.json() == {"detail": "Email is already registered."}


@pytest.mark.parametrize(
    "payload",
    [
        {"email": "not-an-email", "password": "password123"},
        {"email": "short@example.com", "password": "12345"},
        {"email": "toolong@example.com", "password": "p" * 73},
        {"email": "utf8long@example.com", "password": "ệ" * 25},  # 75 UTF-8 bytes
        {"email": "missingpass@example.com"},
        {"password": "password123"},
    ],
)
def test_register_rejects_invalid_payloads_with_422(auth_client, payload: dict) -> None:
    client, _ = auth_client
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 422
    assert response.json() == {"detail": "Request is missing required fields or is malformed."}


def test_login_succeeds_with_valid_credentials_and_case_insensitive_email(auth_client) -> None:
    client, _ = auth_client
    client.post(
        "/api/auth/register",
        json={"email": "login@example.com", "password": "secret123", "full_name": "Login User"},
    )

    response = client.post(
        "/api/auth/login",
        json={"email": "  LOGIN@Example.com ", "password": "secret123"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str)
    assert body["user"]["email"] == "login@example.com"
    assert body["user"]["full_name"] == "Login User"
    assert "password_hash" not in body["user"]


def test_login_rejects_wrong_password_or_unknown_email(auth_client) -> None:
    client, _ = auth_client
    client.post(
        "/api/auth/register",
        json={"email": "real@example.com", "password": "secret123"},
    )

    wrong_pw = client.post(
        "/api/auth/login",
        json={"email": "real@example.com", "password": "wrongpassword"},
    )
    assert wrong_pw.status_code == 401
    assert wrong_pw.json() == {"detail": "Invalid email or password."}

    unknown = client.post(
        "/api/auth/login",
        json={"email": "nobody@example.com", "password": "secret123"},
    )
    assert unknown.status_code == 401
    assert unknown.json() == {"detail": "Invalid email or password."}

    over_72 = client.post(
        "/api/auth/login",
        json={"email": "real@example.com", "password": "x" * 100},
    )
    assert over_72.status_code == 401
    assert over_72.json() == {"detail": "Invalid email or password."}


def test_me_returns_authenticated_user(auth_client) -> None:
    client, _ = auth_client
    reg = client.post(
        "/api/auth/register",
        json={"email": "me@example.com", "password": "secret123", "full_name": "Me User"},
    )
    token = reg.json()["access_token"]

    response = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    assert response.json()["email"] == "me@example.com"
    assert response.json()["full_name"] == "Me User"
    assert "password_hash" not in response.json()


def test_me_rejects_missing_malformed_tampered_and_expired_tokens(auth_client) -> None:
    client, _ = auth_client
    reg = client.post(
        "/api/auth/register",
        json={"email": "expiry@example.com", "password": "secret123"},
    )
    user_id = reg.json()["user"]["id"]

    # Missing header
    r_missing = client.get("/api/auth/me")
    assert r_missing.status_code == 401
    assert r_missing.json() == {"detail": "Not authenticated."}

    # Wrong scheme
    r_scheme = client.get("/api/auth/me", headers={"Authorization": "Basic abcdef"})
    assert r_scheme.status_code == 401
    assert r_scheme.json() == {"detail": "Not authenticated."}

    # Tampered token
    r_tampered = client.get("/api/auth/me", headers={"Authorization": "Bearer not.a.jwt"})
    assert r_tampered.status_code == 401
    assert r_tampered.json() == {"detail": "Invalid or expired token."}

    # Expired token
    expired_payload = {
        "sub": str(user_id),
        "email": "expiry@example.com",
        "iat": datetime.now(timezone.utc) - timedelta(hours=2),
        "exp": datetime.now(timezone.utc) - timedelta(minutes=5),
    }
    expired_token = jwt.encode(
        expired_payload, config.JWT_SECRET_KEY, algorithm=config.JWT_ALGORITHM
    )
    r_expired = client.get(
        "/api/auth/me", headers={"Authorization": f"Bearer {expired_token}"}
    )
    assert r_expired.status_code == 401
    assert r_expired.json() == {"detail": "Invalid or expired token."}

    # Valid token pointing to non-existent user
    ghost_token = create_access_token(user_id=999999, email="ghost@example.com")
    r_ghost = client.get("/api/auth/me", headers={"Authorization": f"Bearer {ghost_token}"})
    assert r_ghost.status_code == 401
    assert r_ghost.json() == {"detail": "Invalid or expired token."}

    # Valid token with out-of-range 64-bit integer user_id must return 401 (never 500 OverflowError)
    huge_id_token = create_access_token(user_id=10**30, email="huge@example.com")
    r_huge = client.get("/api/auth/me", headers={"Authorization": f"Bearer {huge_id_token}"})
    assert r_huge.status_code == 401
    assert r_huge.json() == {"detail": "Invalid or expired token."}


def test_create_access_token_respects_zero_expires_delta() -> None:
    token = create_access_token(
        user_id=1,
        email="zero@example.com",
        expires_delta=timedelta(0),
    )
    decoded = jwt.decode(
        token,
        config.JWT_SECRET_KEY,
        algorithms=[config.JWT_ALGORITHM],
        options={"verify_exp": False},
    )
    assert decoded["exp"] == decoded["iat"]
