from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime
from sqlalchemy.sql import func
from .db import Base

class PantryItem(Base):
    __tablename__ = "pantry_item"
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    qty = Column(Numeric(10, 2), nullable=False)
    unit = Column(String(16), nullable=False)
    expiry_date = Column(Date)
    location = Column(String(32), nullable=False, default="pantry")
    low_stock_threshold = Column(Numeric(10, 2))
    notes = Column(String(255))
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
