from fastapi import Depends

from database import get_db
import models
from oauth2 import require_role
from schemas import DoctorCreate, DoctorResponse
from sqlalchemy.orm import Session
from schemas import DoctorCreate, DoctorUpdate

def create_doctor(db: Session, doctor_data: DoctorCreate):
    doctor = models.Doctor(
        full_name=doctor_data.full_name,
        specialization=doctor_data.specialization,
        qualification=doctor_data.qualification,
        phone_number=doctor_data.phone_number,
        email=doctor_data.email,
        consultation_fee=doctor_data.consultation_fee,
        available_timings=doctor_data.available_timings
    )

    db.add(doctor)
    db.commit()
    db.refresh(doctor)

    return doctor

def get_all_doctors(db:Session):
    return db.query(models.Doctor).all()

def get_doctor_by_id(db: Session, doctor_id: int):
    return db.query(models.Doctor).filter(
        models.Doctor.id == doctor_id
    ).first()
    
def update_doctor(
    db: Session,
    doctor_id: int,
    doctor_data: DoctorUpdate
):
    doctor = db.query(models.Doctor).filter(
        models.Doctor.id == doctor_id
    ).first()

    if doctor is None:
        return None

    setattr(doctor, "full_name", doctor_data.full_name)
    setattr(doctor, "specialization", doctor_data.specialization)
    setattr(doctor, "qualification", doctor_data.qualification)
    setattr(doctor, "phone_number", doctor_data.phone_number)
    setattr(doctor, "email", doctor_data.email)
    setattr(doctor, "consultation_fee", doctor_data.consultation_fee)
    setattr(doctor, "available_timings", doctor_data.available_timings)

    db.commit()
    db.refresh(doctor)

    return doctor

def delete_doctor(db: Session, doctor_id: int):
    doctor = db.query(models.Doctor).filter(
        models.Doctor.id == doctor_id
    ).first()

    if doctor is None:
        return None

    db.delete(doctor)
    db.commit()

    return doctor

