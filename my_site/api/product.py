from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from my_site.database.models import Product
from my_site.database.schema import ProductInputSchema, ProductOutInputSchema
from my_site.database.db import SessionLocal
from typing import List

product_router = APIRouter(prefix='/product', tags=['product'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@product_router.post('/', response_model=ProductOutInputSchema)
async def create_product(product: ProductInputSchema, db: Session = Depends(get_db)):
    product_db = Product(**product.dict())
    db.add(product_db)
    db.commit()
    db.refresh(product_db)
    return product_db

@product_router.get('/', response_model=List[ProductOutInputSchema])
async def list_product(db: Session = Depends(get_db)):
    return db.query(Product).all()


@product_router.get('/{product_id}', response_model=ProductOutInputSchema)
async def detail_product(product_id: int, db: Session = Depends(get_db)):
    product_image = db.query(Product).filter(Product.id == product_id).first()
    if not product_image:
        raise HTTPException(detail='мындай id жок', status_code=404)
    return product_image


@product_router.put('/{product_id}', response_model=dict)
async def update_product(product_id: int, product: ProductInputSchema,
                         db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(detail='мындай id жок', status_code=404)
    for product_key, product_value in product.dict().items():
        setattr(product_db, product_key, product_value)

    db.commit()
    db.refresh(product_db)
    return {'message': 'Категория озгорду'}


@product_router.delete('/{product_id}', response_model=dict)
async def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = db.query(Product).filter(Product.id == product_id).first()
    if not product_db:
        raise HTTPException(detail='мындай id жок', status_code=404)
    db.delete(product_db)
    db.commit()
    return {'message': 'Категория удалить болду'}