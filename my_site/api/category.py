from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_site.database.models import Category
from my_site.database.schema import (
    CategoryInputSchema,
    CategoryOutputSchema
)
from my_site.database.db import SessionLocal
from typing import List

category_router = APIRouter(prefix='/category', tags=['category'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@category_router.post('/', response_model=CategoryOutputSchema)
async def create_category(category: CategoryInputSchema, db: Session = Depends(get_db)):
    category_db = Category(**category.dict())
    db.add(category_db)
    db.commit()
    db.refresh(category_db)
    return category_db

@category_router.get('/', response_model=List[CategoryOutputSchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(Category).all()


@category_router.get('/{category_id}', response_model=CategoryOutputSchema)
async def detail_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='мындай id жок', status_code=404)
    return category


@category_router.put('/{category_id}', response_model=dict)
async def update_category(category_id: int, category: CategoryInputSchema,
                          db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='мындай id жок', status_code=404)
    for category_key, category_value in category.dict().items():
        setattr(category, category_key, category_value)

    db.commit()
    db.refresh(category)
    return {'message': 'Категория озгорду'}


@category_router.delete('/{category_id}', response_model=dict)
async def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == category_id).first()
    if not category:
        raise HTTPException(detail='мындай id жок', status_code=404)
    db.delete(category)
    db.commit()
    return {'message': 'Категория удалить болду'}