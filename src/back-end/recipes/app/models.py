from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship
from .db import Base

class Recipe(Base):
    __tablename__ = "recipe"
    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    servings = Column(Integer, nullable=False)
    cuisines = Column(ARRAY(Text), nullable=False, default=list)
    tags = Column(ARRAY(Text), nullable=False, default=list)

    # >>> relationship (pas Column) <<<
    ingredients = relationship(
        "RecipeIngredient",
        back_populates="recipe",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredient"
    id = Column(Integer, primary_key=True)
    recipe_id = Column(Integer, ForeignKey("recipe.id", ondelete="CASCADE"), nullable=False)
    name = Column(String(255), nullable=False)
    qty = Column(Numeric(10, 2), nullable=False)
    unit = Column(String(32), nullable=False)
    notes = Column(Text)

    recipe = relationship("Recipe", back_populates="ingredients")
