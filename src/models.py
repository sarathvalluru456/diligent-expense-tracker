from pydantic import BaseModel, Field
from datetime import date
from uuid import uuid4


class ExpenseCreate(BaseModel):
    title: str
    amount: float = Field(gt=0)
    category: str
    date: date


class Expense(ExpenseCreate):
    id: str = Field(default_factory=lambda: str(uuid4()))