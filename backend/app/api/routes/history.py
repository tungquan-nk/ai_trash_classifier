"""Classification history and summary endpoints (/api/history/*)."""

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.core.pricing import WasteLabel
from app.models.user import User
from app.schemas.history import (
    HistoryCreateRequest,
    HistoryItemResponse,
    HistoryListResponse,
    HistoryPeriod,
    HistorySummaryResponse,
)
from app.schemas.prediction import ErrorResponse
from app.services.history_service import (
    HistoryForbiddenError,
    HistoryNotFoundError,
    create_history,
    delete_history,
    get_history_summary,
    list_history,
)

router = APIRouter(prefix="/api/history", tags=["history"])


@router.post(
    "",
    response_model=HistoryItemResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        401: {"model": ErrorResponse, "description": "Not authenticated."},
        422: {"model": ErrorResponse, "description": "Validation error."},
    },
)
def save_history(
    payload: HistoryCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HistoryItemResponse:
    """Save a classification session for the authenticated user."""
    return create_history(db, user_id=current_user.id, payload=payload)


@router.get(
    "",
    response_model=HistoryListResponse,
    responses={
        401: {"model": ErrorResponse, "description": "Not authenticated."},
        422: {"model": ErrorResponse, "description": "Invalid query parameters."},
    },
)
def read_history(
    period: HistoryPeriod = Query(default="all"),
    waste_type: WasteLabel | None = Query(default=None),
    search: str | None = Query(default=None, max_length=200),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HistoryListResponse:
    """Retrieve paginated classification history for the authenticated user."""
    return list_history(
        db,
        user_id=current_user.id,
        period=period,
        waste_type=waste_type,
        search=search,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/summary",
    response_model=HistorySummaryResponse,
    responses={
        401: {"model": ErrorResponse, "description": "Not authenticated."},
        422: {"model": ErrorResponse, "description": "Invalid query parameters."},
    },
)
def read_history_summary(
    period: HistoryPeriod = Query(default="all"),
    waste_type: WasteLabel | None = Query(default=None),
    search: str | None = Query(default=None, max_length=200),
    tz_offset_minutes: int = Query(default=0, ge=-720, le=840),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HistorySummaryResponse:
    """Return total savings, recycling stats, scrap basket breakdown, and daily series."""
    return get_history_summary(
        db,
        user_id=current_user.id,
        period=period,
        waste_type=waste_type,
        search=search,
        tz_offset_minutes=tz_offset_minutes,
    )


@router.delete(
    "/{history_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        401: {"model": ErrorResponse, "description": "Not authenticated."},
        403: {"model": ErrorResponse, "description": "Not authorized to delete this record."},
        404: {"model": ErrorResponse, "description": "History record not found."},
        422: {"model": ErrorResponse, "description": "Invalid history ID."},
    },
)
def remove_history(
    history_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Response:
    """Delete a classification history record owned by the authenticated user."""
    try:
        delete_history(db, user_id=current_user.id, history_id=history_id)
    except HistoryNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except HistoryForbiddenError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    return Response(status_code=status.HTTP_204_NO_CONTENT)
