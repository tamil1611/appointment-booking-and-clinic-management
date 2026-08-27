import uuid

import models
from schemas import AppointmentCreate, AppointmentUpdate
from sqlalchemy.orm import Session


def create_appointment(
    db: Session,
    appointment_data: AppointmentCreate
):
    appointment_number = f"APT-{uuid.uuid4().hex[:8].upper()}"

    appointment = models.Appointment(
        appointment_number=appointment_number,
        patient_id=appointment_data.patient_id,
        doctor_id=appointment_data.doctor_id,
        appointment_date=appointment_data.appointment_date,
        time_slot=appointment_data.time_slot,
        reason_for_visit=appointment_data.reason_for_visit,
        status="Scheduled"
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment

def get_all_appointments(db:Session):
    return db.query(models.Appointment).all()

def get_appointment_by_id(
    db: Session,
    appointment_id: int
):
    return db.query(models.Appointment).filter(
        models.Appointment.id == appointment_id
    ).first()
    
    
def update_appointment(
    db: Session,
    appointment_id: int,
    appointment_data: AppointmentUpdate
):
    appointment = db.query(models.Appointment).filter(
        models.Appointment.id == appointment_id
    ).first()

    if appointment is None:
        return None

    setattr(
        appointment,
        "appointment_date",
        appointment_data.appointment_date
    )
    setattr(
        appointment,
        "time_slot",
        appointment_data.time_slot
    )
    setattr(
        appointment,
        "reason_for_visit",
        appointment_data.reason_for_visit
    )
    setattr(
        appointment,
        "status",
        appointment_data.status
    )

    db.commit()
    db.refresh(appointment)

    return appointment

def cancel_appointment(
    db: Session,
    appointment_id: int
):
    appointment = db.query(models.Appointment).filter(
        models.Appointment.id == appointment_id
    ).first()

    if appointment is None:
        return None

    setattr(appointment,"status" , "Cancelled")

    db.commit()
    db.refresh(appointment)

    return appointment