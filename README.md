Appointment Booking & Clinic Management System

A backend REST API built using Python, FastAPI, PostgreSQL, and SQLAlchemy for managing clinic operations such as doctors, patients, appointments, prescriptions, medical records, authentication, and reports.

Features
--------

JWT-based authentication

Role-based authorization

Doctor management

Patient management

Appointment management

Prescription management

Medical record upload

Appointment search and filtering

Double-booking prevention

Appointment status management

Reports dashboard

PostgreSQL database

SQLAlchemy ORM

Alembic database migrations

Swagger/OpenAPI documentation

FastAPI BackgroundTasks support

User Roles

Admin
------

Manage doctors

Manage patients

View all appointments

View reports

Doctor
------

View appointments

Complete appointments

Create prescriptions

Update prescriptions

View patient-related information

Receptionist
------------

Register patients

Schedule appointments

Reschedule appointments

Cancel appointments

Technology Stack
-----------------

Technology	Purpose

Python	Programming language

FastAPI	Backend REST API framework

PostgreSQL	Relational database

SQLAlchemy	ORM

Pydantic	Request/response validation

JWT	Authentication

Alembic	Database migrations

Uvicorn	ASGI server

Swagger/OpenAPI	API documentation

Project Structure
-----------------

appointment_clinic_system/

│

├── app/

│   ├── core/

│   │   ├── config.py

│   │   └── security.py

│   │

│   ├── database/

│   │   └── database.py

│   │

│   ├── models/

│   │   ├── user.py

│   │   ├── doctor.py

│   │   ├── patient.py

│   │   ├── appointment.py

│   │   ├── prescription.py

│   │   └── medical_record.py

│   │

│   ├── repositories/

│   │   ├── doctor_repository.py

│   │   ├── patient_repository.py

│   │   ├── appointment_repository.py

│   │   ├── prescription_repository.py

│   │   ├── medical_record_repository.py

│   │   └── report_repository.py

│   │

│   ├── schemas/

│   │   ├── user.py

│   │   ├── doctor.py

│   │   ├── patient.py

│   │   ├── appointment.py

│   │   ├── prescription.py

│   │   └── medical_record.py

│   │

│   ├── services/

│   │   ├── auth_service.py

│   │   ├── doctor_service.py

│   │   ├── patient_service.py

│   │   ├── appointment_service.py

│   │   ├── prescription_service.py

│   │   ├── medical_record_service.py

│   │   └── report_service.py

│   │

│   ├── routers/

│   │   ├── auth.py

│   │   ├── doctor.py

│   │   ├── patient.py

│   │   ├── appointment.py

│   │   ├── prescription.py

│   │   ├── medical_record.py

│   │   └── report.py

│   │

│   └── main.py

│

├── alembic/

├── alembic.ini

├── .env

├── .gitignore

├── requirements.txt

└── README.md

The .env file should not be committed to GitHub. Add it to .gitignore.

Architecture
------------

The application follows a layered architecture:

Client
  │
  ▼
Router
  │
  ▼
Schema / Validation
  │
  ▼
Service
  │
  ▼
Repository
  │
  ▼
SQLAlchemy ORM
  │
  ▼
PostgreSQL

Router
------

Handles HTTP requests and responses.

Schema
-------

Validates incoming request data and defines response structures using Pydantic.

Service
--------

Contains the application's business logic.

For example, when creating an appointment, the service checks:

Patient exists and is active

Doctor exists and is active

Appointment date is not in the past

Doctor is not already booked

Appointment number is generated

Repository
----------

Handles database operations using SQLAlchemy.

Examples:

Create records

Find records

Update records

Delete/cancel records

Search and filter records

Model
-----

Represents database tables using SQLAlchemy ORM.

Authentication
--------------

The application uses JWT authentication.

Registration
-------------

POST /auth/register

Creates a new user.

Login
-----

POST /auth/login

Returns an access token.

The token is then supplied to protected APIs using:

Authorization: Bearer <access_token>

Swagger can be used to authorize the token through the Authorize button.

Main API Endpoints
------------------

Authentication
--------------

POST /auth/register

POST /auth/login

Doctors
-------


POST   /doctors

GET    /doctors

GET    /doctors/{id}

PUT    /doctors/{id}

DELETE /doctors/{id}

Patients
---------

POST   /patients

GET    /patients

GET    /patients/{id}

PUT    /patients/{id}

DELETE /patients/{id}

Appointments
------------

POST   /appointments

GET    /appointments

GET    /appointments/{id}

PUT    /appointments/{id}

DELETE /appointments/{id}

Appointment operations also support:
------------------------------------

Rescheduling

Cancellation

Completion

Double-booking prevention

Search and filtering

Prescriptions
--------------

POST /prescriptions

GET  /prescriptions

GET  /prescriptions/{id}

PUT  /prescriptions/{id}

Only the doctor assigned to the appointment can create a prescription for that appointment.

Prescriptions can only be created after the appointment is completed.

Medical Records
----------------

POST /medical-records/upload

GET  /medical-records/{patient_id}

Supported file types:
---------------------

PDF

JPG

PNG

Reports
--------

GET /reports/dashboard

GET /reports/appointments

GET /reports/doctors

The dashboard provides:
------------------------

Total patients

Total doctors

Total appointments

Today's appointments

Upcoming appointments

Completed appointments

Cancelled appointments

Most visited doctor

Average daily appointments

Appointment Business Rules

The system prevents doctors from being double-booked for the same:

Doctor + Date + Time Slot

Appointments cannot be created for a date in the past.

Cancelled appointments cannot be updated.

Completed appointments cannot be cancelled.

Prescriptions can only be created for completed appointments.

A doctor can only create prescriptions for their own appointments.

Database
--------

The application uses PostgreSQL with SQLAlchemy ORM.

Database migrations are managed using Alembic.

To create a migration:
----------------------

alembic revision --autogenerate -m "migration message"

To apply migrations:

alembic upgrade head

Installation
------------

1. Clone the repository

git clone <your-github-repository-url>

cd appointment_clinic_system

2. Create a virtual environment

Windows:

python -m venv venv

Activate it:

venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Configure environment variables

Create a .env file:

DATABASE_URL=postgresql://username:password@localhost:5432/appointment_clinic

SECRET_KEY=your-secret-key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30

Use your own PostgreSQL credentials.

Do not commit .env to GitHub.

5. Run database migrations

alembic upgrade head

6. Start the application

uvicorn app.main:app --reload

The application will run at:

http://127.0.0.1:8000

Swagger Documentation

FastAPI automatically provides Swagger UI.

Open:

http://127.0.0.1:8000/docs

ReDoc is also available at:

http://127.0.0.1:8000/redoc

Testing the APIs

Recommended testing flow:

1. Register user

       ↓

2. Login

       ↓

3. Copy JWT access token

       ↓

4. Authorize in Swagger

       ↓

5. Create doctor

       ↓

6. Create patient

       ↓

7. Create appointment

       ↓

8. Complete appointment

       ↓

9. Create prescription

       ↓

10. Upload medical record

       ↓

11. View reports dashboard

Background Tasks

FastAPI BackgroundTasks can be used for operations such as:

Appointment confirmation notifications

Appointment reminders

Prescription notifications

These tasks can execute after the API response without blocking the main request.

Security

The application includes:

JWT authentication

Password hashing

Role-based authorization

Protected API endpoints

Input validation

File type validation

Business rule validation

Sensitive configuration such as database credentials and JWT secrets should be stored 
in environment variables.

Future Improvements

Possible future enhancements include:

Email provider integration

Redis/Celery for distributed background jobs

Pagination

CSV appointment export

Audit logging

Docker support

Automated Pytest test suite

Database schema diagram

Cloud deployment

Improved file storage using object storage

Author

Tamilselvi T

Backend Developer | Python | FastAPI | PostgreSQL | SQLAlchemy