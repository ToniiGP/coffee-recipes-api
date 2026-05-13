from pydantic import BaseModel
from typing import Optional, List

class UserRegister(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Ingredient(BaseModel):
    name: str
    amount: str

class RecipeCreate(BaseModel):
    title: str
    description: str
    ingredients: List[Ingredient]