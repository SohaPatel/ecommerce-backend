from pydantic import BaseModel, Field


class CartAdd(BaseModel):
    product_id: str
    quantity: int = Field(..., gt=0)


class CartResponse(BaseModel):
    id: str
    user_id: str
    product_id: str
    quantity: int

class CartUpdate(BaseModel):
    quantity: int = Field(..., gt=0)
