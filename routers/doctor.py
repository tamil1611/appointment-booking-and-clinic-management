from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas import DoctorCreate, DoctorResponse,DoctorUpdate
from repository.doctor_repository import (create_doctor,
                                          get_all_doctors, 
                                          get_doctor_by_id,
                                          update_doctor,
                                          delete_doctor)
from oauth2 import require_role

router = APIRouter(
    prefix="/doctors",
    tags=["Doctors"]
)


@router.post("/", response_model=DoctorResponse)
def add_doctor(
    doctor_data: DoctorCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin"))
):
    return create_doctor(db, doctor_data)

@router.get("/", response_model=list[DoctorResponse])
def get_doctors(
    db: Session=Depends(get_db),
    current_user=Depends(require_role("admin"))
):
    return get_all_doctors(db)

@router.get("/{doctor_id}", response_model=DoctorResponse)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin"))
):
    doctor = get_doctor_by_id(db, doctor_id)

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    return doctor


@router.put("/{doctor_id}", response_model=DoctorResponse)
def update_doctor_details(
    doctor_id: int,
    doctor_data: DoctorUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin"))
):
    doctor = update_doctor(
        db,
        doctor_id,
        doctor_data
    )

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    return doctor

@router.delete("/{doctor_id}")
def delete_doctor_details(
    doctor_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("admin"))
):
    doctor = delete_doctor(db, doctor_id)

    if doctor is None:
        raise HTTPException(
            status_code=404,
            detail="Doctor not found"
        )

    return {
        "message": "Doctor deleted successfully"
    }