
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user


router = APIRouter(prefix="/bookings", tags=["Bookings"])


# Confirm a temporary hold and create a booking
@router.post(
    "/confirm/{hold_id}",
    response_model=schemas.BookingResponse
)
def confirm_booking(
    hold_id: int,
    booking_data: schemas.BookingConfirm,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db.rollback()

    try:
        # Find the hold to identify its event
        initial_hold = db.get(models.Hold, hold_id)

        if initial_hold is None:
            raise HTTPException(status_code=404, detail="Hold not found")

        # Lock the event first to serialize inventory changes
        event = db.scalar(
            select(models.Event)
            .where(models.Event.id == initial_hold.event_id)
            .with_for_update()
        )

        # Check whether this idempotency key was already used
        existing_booking = db.scalar(
            select(models.Booking).where(
                models.Booking.idempotency_key
                == booking_data.idempotency_key
            )
        )

        if existing_booking:
            if existing_booking.user_id != current_user.id:
                raise HTTPException(
                    status_code=403,
                    detail="This idempotency key belongs to another user"
                )

            if existing_booking.hold_id != hold_id:
                raise HTTPException(
                    status_code=409,
                    detail="This idempotency key was used for another hold"
                )

            db.commit()
            return existing_booking

        # Lock the hold
        hold = db.scalar(
            select(models.Hold)
            .where(models.Hold.id == hold_id)
            .with_for_update()
        )

        if hold is None:
            raise HTTPException(status_code=404, detail="Hold not found")

        # Check ownership
        if hold.user_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You cannot confirm another user's hold"
            )

        # Check hold status
        if hold.status != "active":
            raise HTTPException(
                status_code=409,
                detail=f"Hold cannot be confirmed. Current status: {hold.status}"
            )

        # Check expiry
        if datetime.now(timezone.utc) >= hold.expires_at:
            hold.status = "expired"
            event.available_seats += hold.seats
            db.commit()

            raise HTTPException(
                status_code=409,
                detail="Hold expired. Seats have been released."
            )

        # Create the booking
        new_booking = models.Booking(
            user_id=current_user.id,
            event_id=hold.event_id,
            hold_id=hold.id,
            seats=hold.seats,
            status="confirmed",
            idempotency_key=booking_data.idempotency_key
        )

        hold.status = "confirmed"

        db.add(new_booking)
        db.commit()
        db.refresh(new_booking)

        return new_booking

    except HTTPException:
        db.rollback()
        raise

    except IntegrityError:
        db.rollback()

        # A unique constraint may have been reached by a concurrent retry
        existing_booking = db.query(models.Booking).filter(
            models.Booking.idempotency_key
            == booking_data.idempotency_key
        ).first()

        if (
            existing_booking
            and existing_booking.user_id == current_user.id
            and existing_booking.hold_id == hold_id
        ):
            return existing_booking

        raise HTTPException(
            status_code=409,
            detail="Booking conflict or idempotency key already used"
        )

    except Exception:
        db.rollback()
        raise


# View bookings belonging to the logged-in user
@router.get("/", response_model=list[schemas.BookingResponse])
def my_bookings(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.Booking).filter(
        models.Booking.user_id == current_user.id
    ).order_by(
        models.Booking.created_at.desc()
    ).all()
@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    db.rollback()

    try:
        initial_booking = db.get(models.Booking, booking_id)

        if initial_booking is None:
            raise HTTPException(status_code=404, detail="Booking not found")

        event = db.scalar(
            select(models.Event)
            .where(models.Event.id == initial_booking.event_id)
            .with_for_update()
        )

        booking = db.scalar(
            select(models.Booking)
            .where(models.Booking.id == booking_id)
            .with_for_update()
        )

        if booking.user_id != current_user.id:
            raise HTTPException(
                status_code=403,
                detail="You cannot cancel another user's booking"
            )

        if booking.status == "cancelled":
            db.commit()
            return {
                "message": "Booking is already cancelled",
                "booking_id": booking.id
            }

        booking.status = "cancelled"

        hold = db.get(models.Hold, booking.hold_id)
        if hold:
            hold.status = "cancelled"

        event.available_seats += booking.seats

        db.commit()

        return {
            "message": "Booking cancelled successfully",
            "booking_id": booking.id,
            "seats_released": booking.seats,
            "available_seats": event.available_seats
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise
