from .views import (
    PatientAdmin,
    DentistAdmin,
    ServiceAdmin,
    AppointmentAdmin
)

from fastapi import FastAPI
from sqladmin import Admin
from dental_app.database.db import engine


def setup_admin(dental_app: FastAPI):
    admin = Admin(dental_app, engine)

    admin.add_view(PatientAdmin)
    admin.add_view(DentistAdmin)
    admin.add_view(ServiceAdmin)
    admin.add_view(AppointmentAdmin)