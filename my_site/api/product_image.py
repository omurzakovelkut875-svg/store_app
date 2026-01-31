from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_site.database.models import ProductImage
from my_site.database.schema import ProductImageInputSchema, ProductImageOutInputSchema
from my_site.database.db import SessionLocal
from typing import List

product_image_router = APIRouter(prefix='/product_image', tags=['product_image'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@product_image_router.post('/', response_model=ProductImageOutInputSchema)
async def create_product_image(product_image: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_image_db = ProductImage(**product_image.dict())
    db.add(product_image_db)
    db.commit()
    db.refresh(product_image_db)
    return product_image_db


@product_image_router.get('/', response_model=List[ProductImageOutInputSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{product_image_id}', response_model=ProductImageOutInputSchema)
async def detail_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image:
        raise HTTPException(detail='мындай id жок', status_code=404)
    return product_image


@product_image_router.put('/{product_image_id}', response_model=dict)
async def update_product_image(product_image_id: int, product_image: ProductImageInputSchema,
                               db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail='мындай id жок', status_code=404)
    for product_image_key, product_image_value in product_image.dict().items():
        setattr(product_image_db, product_image_key, product_image_value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': 'Категория озгорду'}


@product_image_router.delete('/{product_image_id}', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail='мындай id жок', status_code=404)
    db.delete(product_image_db)
    db.commit()
    return {'message': 'Категория удалить болду'}