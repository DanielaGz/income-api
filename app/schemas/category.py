from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from enum import Enum

class CategoryType(str, Enum):
    income = "income"
    expense = "expense"
    saving = "saving"

class CategoryGroup(str, Enum):
    needs = "needs"
    wants = "wants"
    savings = "savings"

class CategoryCreate(BaseModel):
    name: str
    type: CategoryType
    group: CategoryGroup
    icon: Optional[str] = "📦"

class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[CategoryType] = None
    group: Optional[CategoryGroup] = None
    icon: Optional[str] = None

class CategoryResponse(BaseModel):
    id: str = Field(alias="_id")
    name: str
    type: CategoryType
    group: CategoryGroup
    icon: str
    
    model_config = ConfigDict(populate_by_name=True)
