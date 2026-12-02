
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    Index,
    func
)
from sqlalchemy.orm import relationship

from app.database import Base


# 1. Users Table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False, default="user")

    __table_args__ = (
        CheckConstraint(
            "role IN ('user', 'organiser')",
            name="check_user_role"
        ),
    )


# 2. Events Table
class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000))
    venue = Column(String(255), nullable=False)
    event_date = Column(DateTime(timezone=True), nullable=False)
    capacity = Column(Integer, nullable=False)
    available_seats = Column(Integer, nullable=False)
    organiser_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint("capacity > 0", name="check_capacity_positive"),
        CheckConstraint(
            "available_seats >= 0 AND available_seats <= capacity",
            name="check_available_seats"
        ),
    )

    organiser = relationship("User")


# 3. Holds Table
class Hold(Base):
    __tablename__ = "holds"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
    event_id = Column(
        Integer,
        ForeignKey("events.id"),
        nullable=False
    )
    seats = Column(Integer, nullable=False)
    status = Column(String(20), nullable=False, default="active")
    expires_at = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    __table_args__ = (
        CheckConstraint("seats > 0", name="check_hold_seats"),
        CheckConstraint(
            "status IN ('active', 'confirmed', 'cancelled', 'expired')",
            name="check_hold_status"
        ),
        Index("ix_holds_event_status_expiry", "event_id", "status", "expires_at"),
    )

    user = relationship("User")
    event = relationship("Event")


# 4. Bookings Table
class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
    event_id = Column(
        Integer,
        ForeignKey("events.id"),
        nullable=False
    )
    hold_id = Column(
        Integer,
        ForeignKey("holds.id"),
        nullable=False,
        unique=True
    )
    seats = Column(Integer, nullable=False)
    status = Column(String(20), nullable=False, default="confirmed")
    idempotency_key = Column(String(255), nullable=False, unique=True)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    __table_args__ = (
        CheckConstraint("seats > 0", name="check_booking_seats"),
        CheckConstraint(
            "status IN ('confirmed', 'cancelled')",
            name="check_booking_status"
        ),
    )

    user = relationship("User")
    event = relationship("Event")
    hold = relationship("Hold")
