from sqlalchemy.orm import Session
from models import MedicalRecord


def create_medical_record(
    db: Session,
    patient_id: int,
    file_name: str,
    file_path: str
):
    record = MedicalRecord(
        patient_id=patient_id,
        file_name=file_name,
        file_path=file_path
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


def get_patient_records(db: Session, patient_id: int):
    return (
        db.query(MedicalRecord)
        .filter(MedicalRecord.patient_id == patient_id)
        .all()
    )