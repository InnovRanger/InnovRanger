from fastapi import APIRouter

from app.schemas.fraud import FraudPredictionRequest, FraudPredictionResponse
from app.services.fraud_engine import fraud_engine

router = APIRouter(prefix="/fraud", tags=["fraud"])


@router.post("/predict", response_model=FraudPredictionResponse)
def predict(payload: FraudPredictionRequest):
    result = fraud_engine.predict(
        payload.amount,
        payload.transaction_frequency,
        payload.location_change,
        payload.spending_pattern,
    )
    return FraudPredictionResponse(**result)
