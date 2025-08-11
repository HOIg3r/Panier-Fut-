from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class PantryItemIn(BaseModel):
    name: str
    qty: float = Field(ge=0)
    unit: str
    expiry_date: Optional[date] = None
    location: str = "pantry"
    low_stock_threshold: Optional[float] = None
    notes: Optional[str] = None

class PantryItemOut(PantryItemIn):
    id: int
    updated_at: str | None = None

    class Config:
        from_attributes = True
