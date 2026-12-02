
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# User Registration
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)


# User Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# User Response
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)


# Login Token Response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Event Creation
class EventCreate(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    description: str | None = None
    venue: str
    event_date: datetime
    capacity: int = Field(gt=0)


# Event Response
class EventResponse(BaseModel):
    id: int
    title: str
    description: str | None
    venue: str
    event_date: datetime
    capacity: int
    available_seats: int
    organiser_id: int

    model_config = ConfigDict(from_attributes=True)


# Seat Hold Request
class HoldCreate(BaseModel):
    event_id: int
    seats: int = Field(gt=0)


# Hold Response
class HoldResponse(BaseModel):
    id: int
    event_id: int
    user_id: int
    seats: int
    status: str
    expires_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Confirm Booking Request
class BookingConfirm(BaseModel):
    idempotency_key: str = Field(min_length=8, max_length=255)


# Booking Response
class BookingResponse(BaseModel):
    id: int
    event_id: int
    user_id: int
    hold_id: int
    seats: int
    status: str
    idempotency_key: str

    model_config = ConfigDict(from_attributes=True)
