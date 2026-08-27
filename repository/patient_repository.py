import models
from schemas import PatientCreate, PatientUpdate
from sqlalchemy.orm import Session


def create_patient(db: Session, patient_data: PatientCreate):
    patient = models.Patient(
        full_name=patient_data.full_name,
        age=patient_data.age,
        gender=patient_data.gender,
        phone_number=patient_data.phone_number,
        address=patient_data.address,
        blood_group=patient_data.blood_group,
        emergency_contact=patient_data.emergency_contact
    )

    db.add(patient)
    db.commit()
    db.refresh(patient)

    return patient

def get_all_patients(db: Session):
    return db.query(models.Patient).all()

def get_patient_by_id(db: Session, patient_id: int):
    return db.query(models.Patient).filter(
        models.Patient.id == patient_id
    ).first()
    

def update_patient(
    db: Session,
    patient_id: int,
    patient_data: PatientUpdate
):
    patient = db.query(models.Patient).filter(
        models.Patient.id == patient_id
    ).first()

    if patient is None:
        return None

    setattr(patient, "full_name", patient_data.full_name)
    setattr(patient, "age", patient_data.age)
    setattr(patient, "gender", patient_data.gender)
    setattr(patient, "phone_number", patient_data.phone_number)
    setattr(patient, "address", patient_data.address)
    setattr(patient, "blood_group", patient_data.blood_group)
    setattr(patient, "emergency_contact", patient_data.emergency_contact)

    db.commit()
    db.refresh(patient)

    return patient

def delete_patient(db: Session, patient_id: int):
    patient = db.query(models.Patient).filter(
        models.Patient.id == patient_id
    ).first()

    if patient is None:
        return None

    db.delete(patient)
    db.commit()

    return patient