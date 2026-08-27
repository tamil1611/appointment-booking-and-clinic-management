from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date

from models import Patient, Doctor, Appointment


def get_dashboard_report(db: Session):

    total_patients = db.query(Patient).count()

    total_doctors = db.query(Doctor).count()

    today = date.today()

    todays_appointments = (
        db.query(Appointment)
        .filter(Appointment.appointment_date == today)
        .count()
    )

    upcoming_appointments = (
        db.query(Appointment)
        .filter(
            Appointment.appointment_date > today,
            Appointment.status != "Cancelled"
        )
        .count()
    )

    completed_appointments = (
        db.query(Appointment)
        .filter(Appointment.status == "Completed")
        .count()
    )

    cancelled_appointments = (
        db.query(Appointment)
        .filter(Appointment.status == "Cancelled")
        .count()
    )

    most_visited = (
        db.query(
            Doctor.full_name,
            func.count(Appointment.id).label("appointment_count")
        )
        .join(Appointment, Appointment.doctor_id == Doctor.id)
        .group_by(Doctor.id, Doctor.full_name)
        .order_by(func.count(Appointment.id).desc())
        .first()
    )

    most_visited_doctor = (
        most_visited.full_name if most_visited else None
    )

    total_appointments = db.query(Appointment).count()

    average_daily_appointments = round(
        total_appointments / 30, 2
    )

    return {
        "total_patients": total_patients,
        "total_doctors": total_doctors,
        "todays_appointments": todays_appointments,
        "upcoming_appointments": upcoming_appointments,
        "completed_appointments": completed_appointments,
        "cancelled_appointments": cancelled_appointments,
        "most_visited_doctor": most_visited_doctor,
        "average_daily_appointments": average_daily_appointments
    }
    
def get_appointment_report(db: Session):

    total = db.query(Appointment).count()

    scheduled = (
        db.query(Appointment)
        .filter(Appointment.status == "Scheduled")
        .count()
    )

    confirmed = (
        db.query(Appointment)
        .filter(Appointment.status == "Confirmed")
        .count()
    )

    completed = (
        db.query(Appointment)
        .filter(Appointment.status == "Completed")
        .count()
    )

    cancelled = (
        db.query(Appointment)
        .filter(Appointment.status == "Cancelled")
        .count()
    )

    no_show = (
        db.query(Appointment)
        .filter(Appointment.status == "No Show")
        .count()
    )

    return {
        "total_appointments": total,
        "scheduled": scheduled,
        "confirmed": confirmed,
        "completed": completed,
        "cancelled": cancelled,
        "no_show": no_show
    }
    
    
def get_doctor_report(db: Session):

    report = (
        db.query(
            Doctor.id,
            Doctor.full_name,
            Doctor.specialization,
            func.count(Appointment.id).label("total_appointments")
        )
        .outerjoin(
            Appointment,
            Appointment.doctor_id == Doctor.id
        )
        .group_by(
            Doctor.id,
            Doctor.full_name,
            Doctor.specialization
        )
        .all()
    )

    return [
        {
            "doctor_id": doctor.id,
            "doctor_name": doctor.full_name,
            "specialization": doctor.specialization,
            "total_appointments": doctor.total_appointments
        }
        for doctor in report
    ]