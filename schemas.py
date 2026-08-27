from pydantic import BaseModel, EmailStr
from datetime import date, datetime


class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str = "receptionist"


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True
        
from pydantic import BaseModel, EmailStr


class DoctorCreate(BaseModel):
    full_name: str
    specialization: str
    qualification: str
    phone_number: str
    email: EmailStr
    consultation_fee: float
    available_timings: str


class DoctorResponse(BaseModel):
    id: int
    full_name: str
    specialization: str
    qualification: str
    phone_number: str
    email: EmailStr
    consultation_fee: float
    available_timings: str

    class Config:
        from_attributes = True
        
class DoctorUpdate(BaseModel):
    full_name: str
    specialization: str
    qualification: str
    phone_number: str
    email: EmailStr
    consultation_fee: float
    available_timings: str
    
class PatientCreate(BaseModel):
    full_name: str
    age: int
    gender: str
    phone_number: str
    address: str
    blood_group: str
    emergency_contact: str


class PatientResponse(BaseModel):
    id: int
    full_name: str
    age: int
    gender: str
    phone_number: str
    address: str
    blood_group: str
    emergency_contact: str

    class Config:
        from_attributes = True
        
class PatientUpdate(BaseModel):
    full_name: str
    age: int
    gender: str
    phone_number: str
    address: str
    blood_group: str
    emergency_contact: str
    
class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_date: date
    time_slot: str
    reason_for_visit: str
class AppointmentResponse(BaseModel):
    id: int
    appointment_number: str
    patient_id: int
    doctor_id: int
    appointment_date: date
    time_slot: str
    reason_for_visit: str
    status: str

    class Config:
        from_attributes = True
        
class AppointmentUpdate(BaseModel):
    appointment_date: date
    time_slot: str
    reason_for_visit: str
    status: str
    
class PrescriptionCreate(BaseModel):
    appointment_id: int
    patient_id: int
    doctor_id: int
    diagnosis: str
    medicines: str
    dosage: str
    instructions: str
    follow_up_date: date | None = None
    
class PrescriptionResponse(BaseModel):
    id: int
    appointment_id: int
    patient_id: int
    doctor_id: int
    diagnosis: str
    medicines: str
    dosage: str
    instructions: str
    follow_up_date: date | None

    class Config:
        from_attributes = True
        
class PrescriptionUpdate(BaseModel):
    diagnosis: str
    medicines: str
    dosage: str
    instructions: str
    follow_up_date: date | None = None
    
class MedicalRecordResponse(BaseModel):
    id: int
    patient_id: int
    file_name: str
    file_path: str
    uploaded_at: datetime

    class Config:
        from_attributes = True
        

class DashboardReport(BaseModel):
    total_patients: int
    total_doctors: int
    todays_appointments: int
    upcoming_appointments: int
    completed_appointments: int
    cancelled_appointments: int
    most_visited_doctor: str | None
    average_daily_appointments: float
        