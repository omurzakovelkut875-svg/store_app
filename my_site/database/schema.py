from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices
from datetime import date, datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    avatar: Optional[str]


class UserLoginSchema(BaseModel):
    username: str
    password: str

class UserProfileOutputSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: str
    password: str
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoices
    avatar: Optional[str]
    date_register: date


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str


class CategoryOutputSchema(BaseModel):
    id: int
    category_image: str
    category_name: str


class SubCategoryInputSchema(BaseModel):
    subcategory_name: str
    category_id: int


class SubCategoryOutputSchema(BaseModel):
    id: int
    subcategory_name: str
    category_id: int


class ProductInputSchema(BaseModel):
    product_name: str
    price: int
    article: int
    description: str
    subcategory_id: int
    product_video: str
    created_date: datetime


class ProductOutInputSchema(BaseModel):
    id: int
    product_name: str
    price: int
    article: int
    description: str
    subcategory_id: int
    product_video: str
    created_date: datetime

class ProductImageInputSchema(BaseModel):
    id: int
    product_id: int
    image: str


class ProductImageOutInputSchema(BaseModel):
    id: int
    product_id: int
    image: str


class ReviewInputSchema(BaseModel):
    products_id: int
    user_id: int
    rating: int
    text: str
    created_date: datetime


class ReviewOutputSchema(BaseModel):
    id: int
    user_id: int
    products_id: int
    rating: int
    text: str
    created_date: datetime