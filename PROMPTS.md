# AI Assistance and Prompt Documentation – SeatSure

## Introduction

AI tools were used as development assistants during the planning, implementation, debugging, and testing of SeatSure – Limited-Capacity Event Booking System.

AI-generated suggestions were reviewed, modified where necessary, and integrated by the developer. The final implementation was tested using the application, API documentation, and available automated tests.

## 1. Project Planning and Architecture

**Prompt:**

Help design a limited-capacity event booking system with user authentication, organiser event management, temporary seat reservations, booking confirmation, cancellation, and protection against overselling.

**Usage:**

Used as guidance for planning the application architecture, backend modules, database entities, API endpoints, and booking workflow.

## 2. Backend Development

**Prompt:**

Help implement a FastAPI backend using PostgreSQL and SQLAlchemy for user registration, JWT authentication, event creation, temporary seat holds, and booking management.

**Usage:**

Assisted with understanding backend structure, API route implementation, request validation, database models, and integration between application modules.

## 3. Seat Reservation and Concurrency Control

**Prompt:**

Explain how database transactions and row-level locking can prevent multiple customers from reserving the same remaining seats in a limited-capacity event booking system.

**Usage:**

Used to understand database locking, transaction handling, seat availability checks, and concurrent reservation scenarios.

## 4. Temporary Hold Expiry

**Prompt:**

Help implement temporary seat reservations with a two-minute expiry and release the reserved seats when the hold expires.

**Usage:**

Assisted with designing hold expiration checks and restoring seat availability after expired reservations.

## 5. Idempotent Booking Confirmation

**Prompt:**

Explain and implement idempotent booking confirmation so repeated requests using the same idempotency key do not create duplicate bookings.

**Usage:**

Used as guidance for handling repeated booking confirmation requests and preventing duplicate booking records.

## 6. Security and Booking Ownership

**Prompt:**

Help implement JWT authentication, role-based access control, and ownership validation so users can access and manage only their own bookings.

**Usage:**

Assisted with authentication logic, organiser permissions, and booking ownership validation.

## 7. Testing and Debugging

**Prompt:**

Help troubleshoot PostgreSQL connection errors, FastAPI issues, missing Python dependencies, and automated test failures.

**Usage:**

AI suggestions were reviewed against actual terminal output, application behavior, and API responses to identify and correct development issues.

## 8. Test Case Planning and Validation

**Prompt:**

Suggest test cases for event creation, seat reservations, hold expiry, booking confirmation, cancellation, idempotency, ownership restrictions, and simultaneous booking requests.

**Usage:**

Used to plan manual API validation and automated endpoint testing.

## Developer Verification and Responsibility

The developer reviewed and integrated AI-assisted suggestions and performed application testing.

The following validation results were recorded:

- User registration and authentication tested.
- Event creation and browsing tested.
- Seat booking and cancellation tested.
- Booking confirmation and booking history tested.
- Three automated API smoke tests passed using Pytest.
- A concurrency test scenario was documented in which two simultaneous requests attempted to reserve one available seat. One request succeeded with HTTP 200, while the other was rejected with HTTP 409.

AI tools served only as development assistants. The developer was responsible for reviewing, modifying, integrating, and validating the project implementation.

