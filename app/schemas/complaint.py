from datetime import datetime
from typing import Literal

from pydantic import BaseModel


class ComplaintCreate(BaseModel):
    order_id: str
    product_id: str
    issue: str
    image_url: str | None = None


class ComplaintResponse(BaseModel):
    id: str
    user_id: str
    order_id: str
    product_id: str
    issue: str
    image_url: str | None
    status: Literal[
        "open",
        "rejected"
    ]
    createdAt: datetime
    updatedAt: datetime