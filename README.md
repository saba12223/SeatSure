# SeatSure – Limited-Capacity Event Booking System

SeatSure is a web-based event booking system developed using FastAPI and PostgreSQL. It allows users to browse events, temporarily reserve seats, confirm bookings, and cancel reservations.

The system is designed to handle limited-capacity events safely using database row locking, preventing multiple customers from booking the same available seats.

## Features

- User registration and login
- JWT-based authentication
- Role-based access control for users and organisers
- Organiser-only event creation
- Browse and view available events
- Temporary seat reservations with a 2-minute expiry
- Booking confirmation with idempotency protection
- Booking cancellation and automatic seat restoration
- View personal booking history
- Automatic release of expired seat holds when events are accessed
- Database row locking to prevent overselling
- Booking ownership verification

## Technology Stack

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Authentication:** JWT
- **Validation:** Pydantic
- **Testing:** Pytest
- **Frontend:** HTML, CSS, JavaScript
- **Deployment:** Render

## Live Deployment

- **Frontend Application:** https://seatsure-frontend-ds5z.onrender.com
- **Backend API:** https://seatsure-9fjy.onrender.com
- **Live API Documentation:** https://seatsure-9fjy.onrender.com/docs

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

### 1. Clone the Repository

```bash
git clone https://github.com/saba12223/SeatSure.git
cd SeatSure
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/seatsure_db
SECRET_KEY=YOUR_SECRET_KEY
```

Replace the placeholder values with your PostgreSQL credentials and a securely generated secret key.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### 6. Create the PostgreSQL Database

Create a PostgreSQL database named:

```text
seatsure_db
```

### 7. Initialize Database Tables

```bash
py -m app.init_db
```

### 8. Start the Backend Server

```bash
py -m uvicorn app.main:app --reload
```

The local backend will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

After starting the local backend, access Swagger UI at:

```text
http://127.0.0.1:8000/docs
```

For the deployed application, use:

https://seatsure-9fjy.onrender.com/docs

## Run Automated Tests

Execute the following command:

```bash
py -m pytest -v
```

The automated smoke tests cover:

- Home endpoint
- Health endpoint
- API documentation availability

## Testing and Validation

The project includes API testing and manual validation of the main booking workflow.

The main application workflow includes:

- User registration and authentication
- Event creation and browsing
- Seat reservation and booking confirmation
- Booking history
- Booking cancellation and seat restoration

Additional system-level test scenarios include:

- Booking idempotency
- Temporary hold expiry
- Booking ownership and access restrictions
- Concurrent seat reservation
- Prevention of seat overselling

Automated smoke tests currently pass **3 out of 3 tests**.

## Project Status

- Backend implementation completed.
- Frontend implementation completed.
- PostgreSQL database integration completed.
- User authentication implemented.
- Event creation and browsing implemented.
- Seat booking and cancellation implemented.
- Booking and access-control features implemented.
- Automated smoke tests passed (3/3).
- Frontend and backend deployed on Render.

## Repository

GitHub: https://github.com/saba12223/SeatSure


