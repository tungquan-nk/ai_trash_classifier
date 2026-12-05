"""Authentication business logic."""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.database import SQLITE_MAX_INT64
from app.core.security import hash_password, verify_password
from app.models.user import User


class EmailAlreadyExistsError(ValueError):
    """Raised when attempting to register with an already-registered email."""


class InvalidCredentialsError(ValueError):
    """Raised when email/password authentication fails."""


def register_user(db: Session, *, email: str, password: str, full_name: str = "") -> User:
    """Create a new user with a bcrypt-hashed password."""
    normalized_email = email.strip().lower()
    existing = db.scalar(select(User).where(User.email == normalized_email))
    if existing is not None:
        raise EmailAlreadyExistsError("Email is already registered.")

    user = User(
        email=normalized_email,
        full_name=full_name.strip(),
        password_hash=hash_password(password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise EmailAlreadyExistsError("Email is already registered.") from exc
    db.refresh(user)
    return user


def authenticate_user(db: Session, *, email: str, password: str) -> User:
    """Validate credentials and return the authenticated user."""
    normalized_email = email.strip().lower()
    user = db.scalar(select(User).where(User.email == normalized_email))
    if user is None or not verify_password(password, user.password_hash):
        raise InvalidCredentialsError("Invalid email or password.")
    return user


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """Fetch a user by primary key, guarding against out-of-range integer IDs."""
    if user_id < 1 or user_id > SQLITE_MAX_INT64:
        return None
    return db.get(User, user_id)
