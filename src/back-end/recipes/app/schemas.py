from typing import List, Optional
from pydantic import BaseModel, Field, conint

class IngredientIn(BaseModel):
    name: str
    qty : float = Field(ge=0)
    unit: str
    notes: Optional[str] = None

class RecipeCreate(BaseModel):
    title: str
    servings: conint(ge=1, le=50)
    cuisines: List[str] = []
    tags: List[str] = []
    ingredients: list[IngredientIn] = Field(default_factory=list, min_length=0)

class IngredientOut(IngredientIn):
    id: int | None = None

class RecipeOut(BaseModel):
    id: int
    title: str
    servings: int
    cuisines: List[str] = []
    tags: List[str] = []
    ingredients: List[IngredientOut] = []

    class Config:
        from_attributes = True

