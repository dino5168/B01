# shared/response.py
from pydantic import BaseModel
from typing import Generic, TypeVar, Optional

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    success: bool
    message: str
    code: str ="200"
    data: Optional[T] = None
    meta: Optional[dict] = None