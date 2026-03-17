from pydantic import BaseModel


class FraudPredictionRequest(BaseModel):
    amount: float
    transaction_frequency: float
    location_change: int
    transaction_hour: int
    spending_pattern: float


class FraudPredictionResponse(BaseModel):
    risk_score: float
    is_fraud: bool
    reason: str
