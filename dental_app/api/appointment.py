from fastapi import APIRouter, Depends, HTTPException
from dental_app.database.models import Appointment
from dental_app.database.schema import AppointmentInputSchema, AppointmentOutSchema
from dental_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

apoi_router = APIRouter(prefix='/appointment', tags=['Appointment'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@apoi_router.post('/', response_model=AppointmentOutSchema)
async def dentists(dentist: AppointmentInputSchema, db: Session = Depends(get_db)):
    review_db = Appointment(**dentist.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@apoi_router.get('/', response_model=List[AppointmentOutSchema])
async def list_services(db: Session = Depends(get_db)):
    return db.query(Appointment).all()

@apoi_router.get('/{dentist_id}/', response_model=AppointmentOutSchema)
async def detail_dentists(dentist_id: int, db: Session = Depends(get_db)):
    review = db.query(Appointment).filter(Appointment.id==dentist_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='Эй мындай  Зубной  жооок!!')
    return review

@apoi_router.put('/{dentist_id}/', response_model=dict)
async def detail_dentists(dentist_id: int, product: AppointmentInputSchema,
                            db: Session = Depends(get_db)):
    review_db = db.query(Appointment).filter(Appointment.id==dentist_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай Кабыл алуу жок', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(review_db, product_key, product_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Кабыл алуу озгорулду'}


@apoi_router.delete(f'/dentist_id/', response_model=dict)
async def detail_dentists(dentist_id: int, db: Session = Depends(get_db)):
    dentist_db = db.query(Appointment).filter(Appointment.id == dentist_id).first()
    if not dentist_db:
        raise  HTTPException(detail='Мындай Кабыл алуу жок', status_code=400)

    db.delete(dentist_db)
    db.commit()
    return {'message': 'Кабыл алуу удалить болду'}