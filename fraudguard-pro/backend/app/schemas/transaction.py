from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
    user_id: UUID
    amount: float = Field(gt=0)
    location: str


class TransactionOut(BaseModel):
    transaction_id: UUID
    user_id: UUID
    amount: float
    location: str
    timestamp: datetime
    risk_score: float
    status: str

    class Config:
        from_attributes = True
