from fastapi import FastAPI
from database import Base, engine
import models
from routers import auth
from routers import doctor
from routers import patient
from routers import appointment
from routers import prescription
from routers import medical_records
from routers import report
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Appointment Booking & Clinic Management System"
)

app.include_router(auth.router)
app.include_router(doctor.router)
app.include_router(patient.router)
app.include_router(appointment.router)
app.include_router(prescription.router)
app.include_router(medical_records.router)
app.include_router(report.router)
@app.get("/")
def root():
    return {"message": "Clinic Management API is running"}

