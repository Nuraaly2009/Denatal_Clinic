from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import ExperienceChoices, ServiceChoices
from datetime import date, datetime, time

class PatientOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    phone_number: Optional[str]
    data_registered: date
    email: EmailStr

class PatientInputSchema(BaseModel):
    first_name: str
    last_name: str
    phone_number: Optional[str]
    email: EmailStr

class UserLoginSchema(BaseModel):
    username: str
    password: str


class DentistOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    experience: ExperienceChoices


class DentistInputSchema(BaseModel):
    first_name: str
    last_name: str
    experience: ExperienceChoices


class ServiceOutSchema(BaseModel):
    id: int
    service_name: ServiceChoices
    price: int
    description: str


class ServiceInputSchema(BaseModel):
    service_name: ServiceChoices
    price: int
    description: str

class AppointmentInputSchema(BaseModel):
    appointment_date: date
    appointment_time: time
    complaint: str

    patient_id: int
    dentist_id: int
    service_id: int

class AppointmentOutSchema(BaseModel):
    id: int
    appointment_date: date
    appointment_time: time
    complaint: str

    patient_id: int
    dentist_id: int
    service_id: int
