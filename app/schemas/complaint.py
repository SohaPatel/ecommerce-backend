from typing import Literal

from pydantic import BaseModel, Field


class ComplaintCreate(BaseModel):
    order_id: str
    product_id: str
    issue: str = Field(..., min_length=10)


class ComplaintResponse(BaseModel):
    id: str
    user_id: str
    order_id: str
    product_id: str
    issue: str
    image_url: str | None = None
    status: Literal["open", "rejected"]