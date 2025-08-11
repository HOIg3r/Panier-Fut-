from sqlalchemy.orm import Session
from . import models, schemas

def create_recipe(db: Session, data: schemas.RecipeCreate) -> models.Recipe:
    rec = models.Recipe(
        title=data.title,
        servings=data.servings,
        cuisines=data.cuisines,
        tags=data.tags,
    )
    db.add(rec)
    db.flush()  # get rec.id

    for ing in data.ingredients:
        db.add(models.RecipeIngredient(
            recipe_id=rec.id,
            name=ing.name,
            qty=ing.qty,
            unit=ing.unit,
            notes=ing.notes
        ))
    db.commit()
    db.refresh(rec)
    return rec

def get_recipe(db: Session, recipe_id: int) -> models.Recipe | None:
    return db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()

def list_recipes(db: Session, cuisine: str | None = None, q: str | None = None):
    query = db.query(models.Recipe)
    if cuisine:
        query = query.filter(models.Recipe.cuisines.any(cuisine))
    if q:
        query = query.filter(models.Recipe.title.ilike(f"%{q}%"))
    return query.order_by(models.Recipe.id.desc()).all()

def delete_recipe(db: Session, recipe_id: int) -> None:
    rec = get_recipe(db, recipe_id)
    if rec:
        db.delete(rec)
        db.commit()
    else:
        raise ValueError(f"Recipe with id {recipe_id} not found")
