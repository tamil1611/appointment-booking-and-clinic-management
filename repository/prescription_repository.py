import models
from sqlalchemy.orm import Session
from schemas import PrescriptionCreate, PrescriptionUpdate


def create_prescription(
    db: Session,
    prescription_data: PrescriptionCreate
):
    prescription = models.Prescription(
        appointment_id=prescription_data.appointment_id,
        patient_id=prescription_data.patient_id,
        doctor_id=prescription_data.doctor_id,
        diagnosis=prescription_data.diagnosis,
        medicines=prescription_data.medicines,
        dosage=prescription_data.dosage,
        instructions=prescription_data.instructions,
        follow_up_date=prescription_data.follow_up_date
    )

    db.add(prescription)
    db.commit()
    db.refresh(prescription)

    return prescription

def get_all_prescriptions(db: Session):
    return db.query(models.Prescription).all()

def get_prescription_by_id(db: Session, prescription_id: int):
    return db.query(models.Prescription).filter(
        models.Prescription.id == prescription_id
    ).first()
    
def update_prescription(
    db: Session,
    prescription_id: int,
    prescription_data: PrescriptionUpdate
):
    prescription = db.query(models.Prescription).filter(
        models.Prescription.id == prescription_id
    ).first()

    if prescription is None:
        return None

    setattr(prescription, "diagnosis", prescription_data.diagnosis)
    setattr(prescription, "medicines", prescription_data.medicines)
    setattr(prescription, "dosage", prescription_data.dosage)
    setattr(prescription, "instructions", prescription_data.instructions)
    setattr(prescription, "follow_up_date", prescription_data.follow_up_date)