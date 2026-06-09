from fastapi import APIRouter, Depends, HTTPException
from dental_app.database.models import Patient
from dental_app.database.schema import PatientOutSchema, PatientInputSchema
from dental_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

patient_router = APIRouter(prefix='/patient', tags=['Patient'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@patient_router.post('/', response_model=PatientOutSchema)
async def create_user(user: PatientInputSchema, db: Session = Depends(get_db)):
    user_db = Patient(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@patient_router.get('/', response_model=List[PatientOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(Patient).all()

@patient_router.get('/{patient_id}/', response_model=PatientOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Patient).filter(Patient.id==user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail='Эй мындай id адам вообще жок деп кой')
    return user
