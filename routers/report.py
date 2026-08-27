from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import DashboardReport
from repository.report_repository import get_appointment_report, get_dashboard_report, get_doctor_report
from oauth2 import get_current_user

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/dashboard", response_model=DashboardReport)
def dashboard_report(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return get_dashboard_report(db)

@router.get("/appointments")
def appointment_report(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_appointment_report(db)

@router.get("/doctors")
def doctor_report(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_doctor_report(db)