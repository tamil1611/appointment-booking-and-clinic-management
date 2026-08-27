from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas import PatientCreate, PatientResponse,PatientUpdate
from repository.patient_repository import (create_patient,
                                           get_all_patients,
                                           get_patient_by_id,
                                           update_patient,
                                           delete_patient)
from oauth2 import require_role

router = APIRouter(
    prefix="/patients",
    tags=["Patients"]
)


@router.post("/", response_model=PatientResponse)
def add_patient(
    patient_data: PatientCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    return create_patient(db, patient_data)

@router.get("/",response_model=list[PatientResponse])
def get_patients(
    db: Session=Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    return get_all_patients(db)

@router.get("/{patient_id}", response_model=PatientResponse)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    patient = get_patient_by_id(db, patient_id)

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return patient

@router.put("/{patient_id}", response_model=PatientResponse)
def update_patient_details(
    patient_id: int,
    patient_data: PatientUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    patient = update_patient(
        db,
        patient_id,
        patient_data
    )

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return patient

@router.delete("/{patient_id}")
def delete_patient_details(
    patient_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    patient = delete_patient(db, patient_id)

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return {
        "message": "Patient deleted successfully"
    }