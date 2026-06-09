from dental_app.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, DateTime, Text, Boolean, TIME
from enum import Enum as PyEnum
from typing import Optional, List
from datetime import date, datetime, time

class ExperienceChoices(str, PyEnum):
    junior = "junior"
    middle = "middle"
    senior = "senior"
    expert = "expert"

class ServiceChoices(str, PyEnum):
    tooth_extraction = "tooth_extraction"
    braces_installation = "braces_installation"
    teeth_cleaning = "teeth_cleaning"
    teeth_whitening = "teeth_whitening"
    cavity_treatment = "cavity_treatment"
    root_canal_treatment = "root_canal_treatment"


class Patient(Base):
    __tablename__ = 'patients'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    phone_number: Mapped[Optional[str]] = mapped_column(String, unique=True)
    data_registered: Mapped[date] = mapped_column(Date, default=date.today)
    email: Mapped[str] = mapped_column(String, unique=True)
    appointments: Mapped[List['Appointment']] = relationship(back_populates='patient',
                                                                cascade='all, delete-orphan')

class Dentist(Base):
    __tablename__ = 'dentist'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    experience: Mapped[ExperienceChoices] = mapped_column(Enum(ExperienceChoices))
    appointment_dentist: Mapped[List['Appointment']] = relationship(back_populates='dentist',
                                                                cascade='all, delete-orphan')


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[ServiceChoices] = mapped_column(Enum(ServiceChoices))
    price: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)

    appointment_services: Mapped[List['Appointment']] = relationship(back_populates='service',
                                                                     cascade='all, delete-orphan')

class Appointment(Base):
    __tablename__ = 'appointments'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    appointment_date: Mapped[date] = mapped_column(Date, default=date.today)
    appointment_time: Mapped[time] = mapped_column(TIME)
    complaint: Mapped[str] = mapped_column(Text)

    patient_id: Mapped[int] = mapped_column(ForeignKey('patients.id'))
    patient: Mapped[Patient] = relationship(Patient, back_populates='appointments')

    dentist_id: Mapped[int] = mapped_column(ForeignKey('dentist.id'))
    dentist: Mapped[Dentist] = relationship(Dentist, back_populates='appointment_dentist')

    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))
    service: Mapped[Service] = relationship(back_populates='appointment_services')




















