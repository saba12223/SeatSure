
# SeatSure – Limited-Capacity Event Booking System

SeatSure is an event booking backend built using FastAPI and PostgreSQL. It allows users to browse events, temporarily reserve seats, confirm bookings, and cancel bookings.

The system uses database row locking to prevent overselling when multiple customers attempt to reserve the same seats.

## Features

- User registration and login
- JWT-based authentication
- Organiser-only event creation
- Browse and view events
- Temporary seat holds with a 2-minute expiry
- Booking confirmation with idempotency protection
- Booking cancellation and seat restoration
- View personal booking history
- Automatic release of expired holds when events are accessed
- Database locking to prevent overselling
- Booking ownership and role-based access control

## Technology Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Pydantic
- Pytest

## Project Structure

## Project Structure

```text
SeatSure/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── init_db.py
│   ├── schemas.py
│   ├── security.py
│   ├── auth.py
│   ├── events.py
│   ├── holds.py
│   └── bookings.py
├── frontend/
│   └── index.html
├── tests/
│   └── test_api.py
├── concurrency_test.py
├── .gitignore
├── requirements.txt
├── README.md
└── PROMPTS.md
```


## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SeatSure
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/seatsure_db
SECRET_KEY=YOUR_SECRET_KEY
```

Use your own PostgreSQL password and a securely generated secret key. Never commit `.env` to GitHub.

### 6. Create the PostgreSQL database

Create a database named:

```text
seatsure_db
```

### 7. Initialize database tables

```bash
py -m app.init_db
```

### 8. Start the application

```bash
py -m uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, open:

http://127.0.0.1:8000/docs

## Run Automated Tests

```bash
py -m pytest -v
```

## Testing

Manual API testing covered registration, authentication, event creation, seat holds, booking confirmation, idempotency, cancellation, ownership restrictions, expiry, and concurrent seat reservations.

The concurrent reservation test verified that only one of two simultaneous requests could reserve the single available seat.

Automated API tests currently cover the home endpoint, health endpoint, and OpenAPI documentation.

## Project Status

## Project Status

- Backend implementation completed.
- Frontend implementation completed.
- User registration and authentication tested.
- Event creation and browsing tested.
- Seat booking and cancellation tested.
- Booking ownership and role-based access tested.
- Concurrent seat reservation tested.
- Automated smoke tests passed (3/3).
- Local application testing completed.
- Cloud deployment pending.
