import os
import shutil

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Patient
from repository.medical_record_repository import (
    create_medical_record,
    get_patient_records
)

router = APIRouter(
    prefix="/medical-records",
    tags=["Medical Records"]
)

UPLOAD_DIR = "uploads/medical_records"

os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_TYPES = {
    "application/pdf",
    "image/jpeg",
    "image/png"
}


@router.post("/upload")
def upload_medical_record(
    patient_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    # Check patient
    patient = (
        db.query(Patient)
        .filter(Patient.id == patient_id)
        .first()
    )

    if not patient:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    # Validate file type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, JPG and PNG files are allowed"
        )
        
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="File name is missing"
        )

    # Create file path
    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Save database details
    record = create_medical_record(
        db,
        patient_id,
        file.filename,
        file_path
    )

    return {
        "message": "Medical report uploaded successfully",
        "record_id": record.id,
        "file_name": record.file_name
    }


@router.get("/{patient_id}")
def get_medical_records(
    patient_id: int,
    db: Session = Depends(get_db)
):
    records = get_patient_records(db, patient_id)

    return records