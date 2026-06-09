from fastapi import APIRouter, Depends, HTTPException
from dental_app.database.models import Service
from dental_app.database.schema import ServiceOutSchema, ServiceInputSchema
from dental_app.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

service_router = APIRouter(prefix='/service', tags=['Service'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@service_router.post('/', response_model=ServiceOutSchema)
async def services(service: ServiceInputSchema, db: Session = Depends(get_db)):
    review_db = Service(**service.dict())
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db

@service_router.get('/', response_model=List[ServiceOutSchema])
async def list_services(db: Session = Depends(get_db)):
    return db.query(Service).all()

@service_router.get('/{services_id}/', response_model=ServiceOutSchema)
async def detail_services(service_id: int, db: Session = Depends(get_db)):
    review = db.query(Service).filter(Service.id==service_id).first()
    if not review:
        raise HTTPException(status_code=400, detail='Эй мындай сервис  жооок!!')
    return review

@service_router.put('/{services_id}/', response_model=dict)
async def update_services(service_id: int, product: ServiceInputSchema,
                            db: Session = Depends(get_db)):
    review_db = db.query(Service).filter(Service.id==service_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай сервис жок', status_code=400)

    for product_key, product_value in product.dict().items():
        setattr(review_db, product_key, product_value)

        db.commit()
        db.refresh(review_db)
        return {'message': 'Сервис озгорулду'}


@service_router.delete(f'/services_id/', response_model=dict)
async def delete_services(service_id: int, db: Session = Depends(get_db)):
    review_db = db.query(Service).filter(Service.id == service_id).first()
    if not review_db:
        raise  HTTPException(detail='Мындай Cервис жок', status_code=400)

    db.delete(review_db)
    db.commit()
    return {'message': 'Cервис удалить болду'}