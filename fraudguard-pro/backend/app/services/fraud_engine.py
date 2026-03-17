from __future__ import annotations

from datetime import datetime
from pathlib import Path

import joblib
import numpy as np

from app.core.config import get_settings
from app.services.feature_engineering import build_features

settings = get_settings()


class FraudEngine:
    def __init__(self) -> None:
        self.model = None
        model_path = Path(settings.model_path)
        if model_path.exists():
            self.model = joblib.load(model_path)

    def predict(self, amount: float, transaction_frequency: float, location_change: int, spending_pattern: float):
        features = build_features(amount, transaction_frequency, location_change, datetime.utcnow(), spending_pattern)
        vector = np.array([[features[k] for k in ["amount", "transaction_frequency", "location_change", "transaction_hour", "spending_pattern"]]])
        if self.model is None:
            score = min(0.99, (amount / 10000.0) + 0.1 * location_change + 0.05 * transaction_frequency)
        else:
            if hasattr(self.model, "predict_proba"):
                score = float(self.model.predict_proba(vector)[0][1])
            else:
                raw = self.model.decision_function(vector)[0]
                score = float(1 / (1 + np.exp(-raw)))

        is_fraud = score > 0.8
        reason = "High anomaly score" if is_fraud else "Within expected behavior"
        return {"risk_score": score, "is_fraud": is_fraud, "reason": reason}


fraud_engine = FraudEngine()
