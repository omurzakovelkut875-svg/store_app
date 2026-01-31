from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_site.database.models import SubCategory
from my_site.database.schema import (
    SubCategoryInputSchema,
    SubCategoryOutputSchema
)
from my_site.database.db import SessionLocal
from typing import List

sub_category_router = APIRouter(prefix='/sub_category', tags=['sub_category'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@sub_category_router.post('/', response_model=SubCategoryOutputSchema)
async def create_subcategory(subcategory: SubCategoryInputSchema, db: Session = Depends(get_db)):
    subcategory_db = SubCategory(**subcategory.dict())
    db.add(subcategory_db)
    db.commit()
    db.refresh(subcategory_db)
    return subcategory_db

@sub_category_router.get('/', response_model=List[SubCategoryOutputSchema])
async def list_category(db: Session = Depends(get_db)):
    return db.query(SubCategory).all()


@sub_category_router.get('/{category_id}', response_model=SubCategoryOutputSchema)
async def detail_subcategory(category_id: int, db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id == category_id).first()
    if not subcategory:
        raise HTTPException(detail='мындай id жок', status_code=404)
    return subcategory


@sub_category_router.put('/{category_id}', response_model=dict)
async def update_category(subcategory_id: int, subcategory: SubCategoryInputSchema,
                          db: Session = Depends(get_db)):
    subcategory = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory:
        raise HTTPException(detail='мындай id жок', status_code=404)
    for subcategory_key, subcategory_value in subcategory.dict().items():
        setattr(subcategory, subcategory_key, subcategory_value)

    db.commit()
    db.refresh(subcategory)
    return {'message': 'Категория озгорду'}


@sub_category_router.delete('/{category_id}', response_model=dict)
async def delete_category(subcategory_id: int, db: Session = Depends(get_db)):
    category = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not category:
        raise HTTPException(detail='мындай id жок', status_code=404)
    db.delete(category)
    db.commit()
    return {'message': 'Категория удалить болду'}