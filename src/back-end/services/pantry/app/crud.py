from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas

def create_item(db: Session, data: schemas.PantryItemIn) -> models.PantryItem:
    item = models.PantryItem(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_item(db: Session, item_id: int):
    return db.get(models.PantryItem, item_id)

def list_items(db: Session, q: str | None = None):
    stmt = select(models.PantryItem)
    if q:
        stmt = stmt.where(models.PantryItem.name.ilike(f"%{q}%"))
    stmt = stmt.order_by(models.PantryItem.updated_at.desc())
    return db.execute(stmt).scalars().all()

def update_item(db: Session, item_id: int, data: schemas.PantryItemIn):
    item = get_item(db, item_id)
    if not item:
        return None
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    return item

def delete_item(db: Session, item_id: int):
    item = get_item(db, item_id)
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True

def list_low_stock(db: Session):
    stmt = select(models.PantryItem).where(
        models.PantryItem.low_stock_threshold.isnot(None),
        models.PantryItem.qty <= models.PantryItem.low_stock_threshold
    )
    return db.execute(stmt).scalars().all()
