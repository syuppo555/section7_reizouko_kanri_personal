from datetime import date, datetime
from pydantic import BaseModel, Field

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    quantity: int = Field(default=1, ge=0)
    unit: str = Field(default="pcs", max_length=20)
    expires_on: date | None = None

class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    quantity: int | None = Field(default=None, ge=0)
    unit: str | None = Field(default=None, max_length=20)
    expires_on: date | None = None

class ItemOut(BaseModel):
    id: int
    name: str
    quantity: int
    unit: str
    expires_on: date | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
