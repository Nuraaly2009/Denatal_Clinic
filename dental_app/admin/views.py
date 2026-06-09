from dental_app.database.models import (
    Patient,
    Dentist,
    Service,
    Appointment
)

from sqladmin import ModelView


class PatientAdmin(ModelView, model=Patient):
    column_list = [Patient.id, Patient.first_name, Patient.last_name,
                   Patient.phone_number, Patient.email,
                   Patient.data_registered]


class DentistAdmin(ModelView, model=Dentist):
    column_list = [Dentist.id, Dentist.first_name,
                   Dentist.last_name, Dentist.experience]


class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.id, Service.service_name,
                   Service.price, Service.description]


class AppointmentAdmin(ModelView, model=Appointment):
    column_list = [Appointment.id, Appointment.appointment_date,
                   Appointment.appointment_time, Appointment.complaint,
                   Appointment.patient_id, Appointment.dentist_id,
                   Appointment.service_id]