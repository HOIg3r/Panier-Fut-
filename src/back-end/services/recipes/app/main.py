from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .db import engine, Base, SessionLocal
from . import models, schemas, crud

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Recipes Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/healthz")
def health_check():
    return {"status": "ok"}

@app.post("/recipes", response_model=schemas.RecipeOut, status_code=201)
def create_recipe(data: schemas.RecipeCreate, db: Session = Depends(get_db)):
    return crud.create_recipe(db, data)

@app.get("/recipes/{rid}", response_model=schemas.RecipeOut)
def get_recipe(rid: int, db: Session = Depends(get_db)):
    rec = crud.get_recipe(db, rid)
    if not rec:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return rec

@app.get("/recipes", response_model=list[schemas.RecipeOut])
def list_recipes(cuisine: str | None = None, q: str | None = None, db: Session = Depends(get_db)):
    recs = crud.list_recipes(db, cuisine=cuisine, q=q)
    return [schemas.RecipeOut.model_validate(r) for r in recs]

@app.get("/recipes/{rid}/scale", response_model=schemas.RecipeOut)
def scale_recipe(rid: int, servings: int, db: Session = Depends(get_db)):
    rec = crud.get_recipe(db, rid)
    if not rec:
        raise HTTPException(status_code=404, detail="Recipe not found")
    factor = servings / rec.servings
    scaled = schemas.RecipeOut.model_validate(rec)
    scaled.servings = servings
    for ing in scaled.ingredients:
        ing.qty = round(float(ing.qty) * factor, 2)
    return scaled

@app.delete("/recipes/{rid}", status_code=204)
def delete_recipe(rid: int, db: Session = Depends(get_db)):
    rec = crud.get_recipe(db, rid)
    if not rec:
        raise HTTPException(status_code=404, detail="Recipe not found")
    crud.delete_recipe(db, rid)
    return {"status": "deleted"}
