
# AI Assistance and Prompt Documentation – SeatSure

AI tools were used as development assistants during the implementation of SeatSure. The developer reviewed, tested, and integrated the generated suggestions.

## 1. Project Planning

**Prompt:**  
Help design a limited-capacity event booking system with user authentication, organiser event management, temporary seat reservations, booking confirmation, cancellation, and protection against overselling.

**Usage:**  
Used to plan the backend architecture, API modules, database entities, and booking workflow.

## 2. Backend Development

**Prompt:**  
Help implement a FastAPI backend using PostgreSQL and SQLAlchemy for user registration, JWT authentication, event creation, seat holds, and booking management.

**Usage:**  
Assisted with backend structure, API routes, request validation, and database models.

## 3. Seat Reservation and Concurrency

**Prompt:**  
Explain how database row locking and transactions can prevent two customers from reserving the same remaining seats.

**Usage:**  
Assisted with implementing row-level locking, availability checks, and seat allocation.

## 4. Hold Expiry

**Prompt:**  
Implement temporary seat holds with a two-minute expiry and automatically release seats when holds expire.

**Usage:**  
Assisted with expiry checks and returning released seats to event availability.

## 5. Booking Confirmation

**Prompt:**  
Implement idempotent booking confirmation so repeated requests with the same idempotency key do not create duplicate bookings.

**Usage:**  
Assisted with booking confirmation and duplicate-request handling.

## 6. Security and Ownership

**Prompt:**  
Implement role-based access control and ensure users can only view or cancel their own bookings and holds.

**Usage:**  
Assisted with organiser permissions, JWT authentication, and ownership validation.

## 7. Testing and Debugging

**Prompt:**  
Help troubleshoot PostgreSQL connection issues, API errors, missing Python packages, and automated test failures.

**Usage:**  
AI suggestions were tested and corrected based on actual terminal output and API responses.

## 8. Validation

**Prompt:**  
Suggest test cases for event booking, seat expiry, booking cancellation, idempotency, ownership restrictions, and simultaneous seat reservation.

**Usage:**  
Used to plan manual API tests and automated endpoint tests.

## Developer Verification

All implemented features were tested through the running application and Swagger API documentation.

The concurrency test used two simultaneous requests for one available seat. One request succeeded with HTTP 200, while the other was rejected with HTTP 409.

Three automated API tests passed using pytest.

AI-generated suggestions were reviewed, modified where necessary, and tested before integration.
