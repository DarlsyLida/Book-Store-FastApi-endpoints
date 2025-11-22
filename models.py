from pydantic import BaseModel
from typing import Optional

class Book(BaseModel):
    title: str
    author: str
    price: float
    in_stock: bool

class UpdateBook(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    in_stock: Optional[bool] = None
