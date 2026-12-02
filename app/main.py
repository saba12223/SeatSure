
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth import router as auth_router
from app.events import router as events_router
from app.holds import router as holds_router
from app.bookings import router as bookings_router

app = FastAPI(
    title="SeatSure API",
    description="Limited-Capacity Event Booking System",
    version="1.0.0"
)

# Allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(events_router)
app.include_router(holds_router)
app.include_router(bookings_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to SeatSure!",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
