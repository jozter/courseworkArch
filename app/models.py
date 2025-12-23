from pydantic import BaseModel, Field
from typing import List, Optional

class OrderCreate(BaseModel):
    customer: str = Field(..., min_length=1, max_length=100)
    items: List[str] = Field(default_factory=list)
    total: float = Field(..., ge=0)

class Order(BaseModel):
    id: str
    customer: str
    items: List[str]
    total: float
    status: str
