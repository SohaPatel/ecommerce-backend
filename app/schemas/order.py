from typing import List, Literal

from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    product_id: str
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)


class OrderCreate(BaseModel):
    pass


class OrderResponse(BaseModel):
    id: str
    user_id: str
    items: List[OrderItem]
    total_amount: float
    status: Literal[
        "pending",
        "shipped",
        "delivered",
        "cancelled"
    ]
    createdAt: str
    updatedAt: str