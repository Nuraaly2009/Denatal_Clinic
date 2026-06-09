from fastapi import APIRouter, Depends, HTTPException
from dental_app.database.models import Dentist
from dental_app.database.schema import DentistOutSchema, DentistInputSchema
from dental_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

dentist_router = APIRouter(prefix='/dentist', tags=['Dentist'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@dentist_router.post('/', response_model=DentistOutSchema)
async def dentists(dentist: DentistInputSchema, db: Session = Depends(get_db)):
    review_db = Dentist(**dentist.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@dentist_router.get('/', response_model=List[DentistOutSchema])
async def list_services(db: Session = Depends(get_db)):
    return db.query(Dentist).all()

@dentist_router.get('/{dentist_id}/', response_model=DentistOutSchema)
async def detail_dentists(dentist_id: int, db: Session = Depends(get_db)):
    review = db.query(Dentist).filter(Dentist.id==dentist_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='Эй мындай  Зубной  жооок!!')
    return review

@dentist_router.put('/{dentist_id}/', response_model=dict)
async def detail_dentists(dentist_id: int, product: DentistInputSchema,
                            db: Session = Depends(get_db)):
    review_db = db.query(Dentist).filter(Dentist.id==dentist_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай Зубной жок', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(review_db, product_key, product_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Зубной озгорулду'}


@dentist_router.delete(f'/dentist_id/', response_model=dict)
async def detail_dentists(dentist_id: int, db: Session = Depends(get_db)):
    dentist_db = db.query(Dentist).filter(Dentist.id == dentist_id).first()
    if not dentist_db:
        raise  HTTPException(detail='Мындай Зубной жок', status_code=400)

    db.delete(dentist_db)
    db.commit()
    return {'message': 'Зубной удалить болду'}