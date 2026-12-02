
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user


router = APIRouter(prefix="/holds", tags=["Seat Holds"])

HOLD_DURATION_MINUTES = 2


# Create a temporary seat hold
@router.post("/", response_model=schemas.HoldResponse)
def create_hold(
    hold_data: schemas.HoldCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    # End the read transaction started during authentication
    db.rollback()

    now = datetime.now(timezone.utc)

    try:
        # Lock the event row so concurrent requests cannot
        # reserve the same available seats.
        event = db.scalar(
            select(models.Event)
            .where(models.Event.id == hold_data.event_id)
            .with_for_update()
        )

        if event is None:
            raise HTTPException(status_code=404, detail="Event not found")

        # Release expired holds before checking availability
        expired_holds = db.scalars(
            select(models.Hold)
            .where(
                models.Hold.event_id == event.id,
                models.Hold.status == "active",
                models.Hold.expires_at <= now
            )
            .with_for_update()
        ).all()

        for old_hold in expired_holds:
            old_hold.status = "expired"
            event.available_seats += old_hold.seats

        if event.available_seats < hold_data.seats:
            db.commit()
            raise HTTPException(
                status_code=409,
                detail="Not enough seats available"
            )

        # Reserve seats inside the same transaction
        event.available_seats -= hold_data.seats

        new_hold = models.Hold(
            user_id=current_user.id,
            event_id=event.id,
            seats=hold_data.seats,
            status="active",
            expires_at=now + timedelta(
                minutes=HOLD_DURATION_MINUTES
            )
        )

        db.add(new_hold)
        db.commit()
        db.refresh(new_hold)

        return new_hold

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise


# Cancel a temporary hold
@router.delete("/{hold_id}")
def cancel_hold(
    hold_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db.rollback()

    try:
        # Find the hold to identify its event
        initial_hold = db.get(models.Hold, hold_id)

        if initial_hold is None:
            raise HTTPException(status_code=404, detail="Hold not found")

        event_id = initial_hold.event_id

        # Always lock event first to serialize inventory changes
        event = db.scalar(
            select(models.Event)
            .where(models.Event.id == event_id)
            .with_for_update()
        )

        hold = db.scalar(
            select(models.Hold)
            .where(models.Hold.id == hold_id)
            .with_for_update()
        )

        if hold is None:
            raise HTTPException(status_code=404, detail="Hold not found")

        if hold.user_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You cannot cancel another user's hold"
            )

        if hold.status == "confirmed":
            raise HTTPException(
                status_code=409,
                detail="This hold has already been confirmed"
            )

        if hold.status in ("cancelled", "expired"):
            db.commit()
            return {
                "message": "Hold is already cancelled or expired",
                "hold_id": hold.id,
                "status": hold.status
            }

        if datetime.now(timezone.utc) >= hold.expires_at:
            hold.status = "expired"
        else:
            hold.status = "cancelled"

        event.available_seats += hold.seats

        db.commit()

        return {
            "message": "Hold cancelled and seats released",
            "hold_id": hold.id,
            "status": hold.status
        }

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise
