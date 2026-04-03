from pydantic import BaseModel, Field, validator
from datetime import date
from typing import Optional
from enum import Enum

class TransactionTypeEnum(str, Enum):
    income = "income"
    expense = "expense"

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, description="Amount must be strictly greater than 0")
    type: TransactionTypeEnum
    category: str = Field(..., min_length=1)
    date: date
    notes: Optional[str] = None

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int

    class Config:
        from_attributes = True  # Allows Pydantic to read SQLAlchemy models