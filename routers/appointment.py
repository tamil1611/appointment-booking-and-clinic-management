from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas import AppointmentCreate, AppointmentResponse,AppointmentUpdate
from repository.appointment_repository import (create_appointment,
                                               get_all_appointments,
                                               get_appointment_by_id,
                                               update_appointment,
                                               cancel_appointment)
from oauth2 import require_role

router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"]
)


@router.post("/", response_model=AppointmentResponse)
def book_appointment(
    appointment_data: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    return create_appointment(db, appointment_data)

@router.get("/", response_model=list[AppointmentResponse])
def get_appointments(
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    return get_all_appointments(db)


@router.get("/{appointment_id}", response_model=AppointmentResponse)
def get_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    appointment = get_appointment_by_id(
        db,
        appointment_id
    )

    if appointment is None:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    return appointment

@router.put(
    "/{appointment_id}",
    response_model=AppointmentResponse
)
def update_appointment_details(
    appointment_id: int,
    appointment_data: AppointmentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    appointment = update_appointment(
        db,
        appointment_id,
        appointment_data
    )

    if appointment is None:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    return appointment

@router.delete(
    "/{appointment_id}",
    response_model=AppointmentResponse
)
def cancel_appointment_details(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_role("receptionist"))
):
    appointment = cancel_appointment(
        db,
        appointment_id
    )

    if appointment is None:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    return appointment