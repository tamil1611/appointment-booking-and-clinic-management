from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from schemas import PrescriptionCreate, PrescriptionResponse, PrescriptionUpdate
from repository.prescription_repository import (create_prescription,
                                                get_all_prescriptions, 
                                                get_prescription_by_id,
                                                update_prescription)
from oauth2 import get_current_user, require_role

router = APIRouter(
    prefix="/prescriptions",
    tags=["Prescriptions"]
)


@router.post(
    "/",
    response_model=PrescriptionResponse
)
def create_new_prescription(
    prescription_data: PrescriptionCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("doctor"))
):
    return create_prescription(
        db,
        prescription_data
    )
    
@router.get("/",response_model=list[PrescriptionResponse])
def get_prescriptions(
    db: Session=Depends(get_db),
    current_user=Depends(require_role("doctor"))
):
    return get_all_prescriptions(db)

@router.get("/{prescription_id}", response_model=PrescriptionResponse)
def get_prescription_details(
    prescription_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("doctor"))
):
    prescription = get_prescription_by_id(db, prescription_id)

    if prescription is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    return prescription

@router.put("/{prescription_id}", response_model=PrescriptionResponse)
def update_prescription_details(
    prescription_id: int,
    prescription_data: PrescriptionUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("doctor"))
):
    prescription = update_prescription(
        db,
        prescription_id,
        prescription_data
    )

    if prescription is None:
        raise HTTPException(
            status_code=404,
            detail="Prescription not found"
        )

    return prescription
