
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user


router = APIRouter(prefix="/events", tags=["Events"])


# Release expired holds and return seats to availability
def release_expired_holds(db: Session, event_id: int):
    now = datetime.now(timezone.utc)

    event = db.scalar(
        select(models.Event)
        .where(models.Event.id == event_id)
        .with_for_update()
    )

    if event is None:
        return

    expired_holds = db.scalars(
        select(models.Hold).where(
            models.Hold.event_id == event_id,
            models.Hold.status == "active",
            models.Hold.expires_at <= now
        ).with_for_update()
    ).all()

    for hold in expired_holds:
        hold.status = "expired"
        event.available_seats += hold.seats

    db.commit()


# 1. Create an event (Organiser only)
@router.post("/", response_model=schemas.EventResponse)
def create_event(
    event_data: schemas.EventCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "organiser":
        raise HTTPException(
            status_code=403,
            detail="Only organisers can create events"
        )

    new_event = models.Event(
        title=event_data.title,
        description=event_data.description,
        venue=event_data.venue,
        event_date=event_data.event_date,
        capacity=event_data.capacity,
        available_seats=event_data.capacity,
        organiser_id=current_user.id
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# 2. Browse all events
@router.get("/", response_model=list[schemas.EventResponse])
def get_events(db: Session = Depends(get_db)):
    event_ids = db.scalars(select(models.Event.id)).all()

    for event_id in event_ids:
        release_expired_holds(db, event_id)

    return db.query(models.Event).order_by(
        models.Event.event_date
    ).all()


# 3. View one event
@router.get("/{event_id}", response_model=schemas.EventResponse)
def get_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    event = db.query(models.Event).filter(
        models.Event.id == event_id
    ).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    release_expired_holds(db, event_id)
    db.refresh(event)

    return event
