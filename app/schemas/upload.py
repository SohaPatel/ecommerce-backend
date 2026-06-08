from typing import Literal

from pydantic import BaseModel


class FileUploadResponse(BaseModel):
    id: str
    user_id: str
    file_url: str
    file_type: Literal["product", "complaint"]