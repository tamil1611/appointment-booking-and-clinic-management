from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Boolean,DateTime
from sqlalchemy.sql import func
from database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(String, default="receptionist", nullable=False)
    is_active = Column(Boolean, default=True)
    
class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    qualification = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    consultation_fee = Column(Float, nullable=False)
    available_timings = Column(String, nullable=False)
    
    appointments= relationship("Appointment",back_populates="doctor")
    
class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    address = Column(String, nullable=False)
    blood_group = Column(String, nullable=False)
    emergency_contact = Column(String, nullable=False)
    
    appointments= relationship("Appointment",back_populates="patient")
    
class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    appointment_number = Column(
        String,
        unique=True,
        nullable=False
    )

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        nullable=False
    )

    appointment_date = Column(Date, nullable=False)

    time_slot = Column(String, nullable=False)

    reason_for_visit = Column(String, nullable=False)

    status = Column(
        String,
        default="Scheduled",
        nullable=False
    )
    
    patient= relationship("Patient",back_populates="appointments")
    doctor= relationship("Doctor",back_populates="appointments")
    
class Prescription(Base):
    __tablename__= "prescriptions"

    id = Column(Integer, primary_key=True, index=True)

    appointment_id = Column(
        Integer,
        ForeignKey("appointments.id"),
        nullable=False
    )

    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        nullable=False
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        nullable=False
    )

    diagnosis = Column(String, nullable=False)
    medicines = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    instructions = Column(String, nullable=False)
    follow_up_date = Column(Date, nullable=True)
    

class MedicalRecord(Base):
    __tablename__="medical_records"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    file_name = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    uploaded_at = Column(DateTime, server_default=func.now())
