from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from enum import Enum

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"
    saving = "saving"

class TransactionCreate(BaseModel):
    user_id: str
    type: TransactionType
    category: str
    amount: float
    description: Optional[str] = None
    date: datetime

class TransactionUpdate(BaseModel):
    type: Optional[TransactionType] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    description: Optional[str] = None
    date: Optional[datetime] = None

class TransactionResponse(BaseModel):
    id: str = Field(alias="_id")
    user_id: str
    type: TransactionType
    category: str
    amount: float
    description: Optional[str] = None
    date: datetime
    created_at: datetime
    
    model_config = ConfigDict(populate_by_name=True)
