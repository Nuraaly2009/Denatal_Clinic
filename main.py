from fastapi import FastAPI
from dental_app.api import service, patient, dentist, appointment
from dental_app.admin.setup import setup_admin
import uvicorn

dental_app = FastAPI(title='Dental Clinic')

dental_app.include_router(service.service_router)
dental_app.include_router(patient.patient_router)
dental_app.include_router(dentist.dentist_router)
dental_app.include_router(appointment.apoi_router)

setup_admin(dental_app)

if __name__ == "__main__":
    uvicorn.run("main:dental_app", host="127.0.0.1", port=8020, reload=True)