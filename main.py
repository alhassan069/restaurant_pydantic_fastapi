from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from enum import Enum

app = FastAPI()


@app.get('/')
def server_check():
    return "Server is running!"



class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    
class FoodItem(BaseModel):
    
    
    # id: Integer (auto-generated, primary key)
    id: Optional[int] = Field(default=None, title="ID", description="Auto-generated primary key")
    # name: String (3-100 characters, required)
    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        title="Name",
        description="Name of the food item (3-100 characters)"
    )
   
# description: String (10-500 characters, required)
    description: str = Field(
        ...,
        min_length=10,
        max_length=500,
        title="Description",
        description="Description of the food item (10-500 characters)"
    )

    
    category: FoodCategory = Field(
        ...,
        title="Category",
        description="Category of the food item (appetizer, main_course, dessert)"
    )
    # category: FoodCategory enum (required)
    # price: Decimal (must be positive, max 2 decimal places)
    # is_available: Boolean (default True)
    # preparation_time: Integer (minutes, 1-120)
    # ingredients: List of strings (at least 1 ingredient)
    # calories: Optional integer (if provided, must be positive)
    # is_vegetarian: Boolean (default False)
    # is_spicy: Boolean (default False)
    price: float = Field(
        ...,
        ge=0,
        
    )
    is_available: bool = True
    preparation_time: int
    ingredients: List[str]
    calories: Optional[int] = None
    is_vegetarian: bool = False
    is_spicy: bool = False