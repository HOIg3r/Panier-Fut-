from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .db import engine, Base, SessionLocal
from . import models, schemas, crud
from typing import List

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Pantry Service", version="0.1.0")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/pantry", response_model=schemas.PantryItemOut, status_code=201)
def create_item(data: schemas.PantryItemIn, db: Session = Depends(get_db)):
    return crud.create_item(db, data)

@app.get("/pantry", response_model=List[schemas.PantryItemOut])
def list_items(q: str | None = None, db: Session = Depends(get_db)):
    return crud.list_items(db, q=q)

@app.get("/pantry/{item_id}", response_model=schemas.PantryItemOut)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(404, "Item not found")
    return item

@app.put("/pantry/{item_id}", response_model=schemas.PantryItemOut)
def update_item(item_id: int, data: schemas.PantryItemIn, db: Session = Depends(get_db)):
    item = crud.update_item(db, item_id, data)
    if not item:
        raise HTTPException(404, "Item not found")
    return item

@app.delete("/pantry/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_item(db, item_id)
    if not ok:
        raise HTTPException(404, "Item not found")

@app.get("/pantry/low-stock", response_model=List[schemas.PantryItemOut])
def low_stock(db: Session = Depends(get_db)):
    return crud.list_low_stock(db)
