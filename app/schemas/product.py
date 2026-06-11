from typing import List

from pydantic import BaseModel, Field
from datetime import datetime

class ProductCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    description: str = Field(..., min_length=5)
    category: str
    price: float = Field(..., gt=0)
    brand: str
    images: List[str] = Field(default_factory=list)
    quantity: int = Field(..., ge=0)


class ProductUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=200)
    description: str | None = Field(default=None, min_length=5)
    category: str | None = None
    price: float | None = Field(default=None, gt=0)
    brand: str | None = None
    images: List[str] | None = None
    quantity: int | None = Field(default=None, ge=0)


class ProductResponse(BaseModel):
    id: str
    title: str
    description: str
    category: str
    price: float
    rating: float
    brand: str
    images: List[str]
    seller_id: str
    quantity: int
    pdf_url: str | None = None
    createdAt: datetime
    updatedAt: datetime