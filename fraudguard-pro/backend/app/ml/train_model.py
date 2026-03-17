from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier, VotingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from xgboost import XGBClassifier


OUTPUT = Path("app/ml/artifacts/fraud_model.joblib")


def generate_synthetic_data(n: int = 5000) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    df = pd.DataFrame(
        {
            "amount": rng.uniform(1, 20000, n),
            "transaction_frequency": rng.uniform(0, 15, n),
            "location_change": rng.integers(0, 2, n),
            "transaction_hour": rng.integers(0, 24, n),
            "spending_pattern": rng.uniform(0.1, 3.5, n),
        }
    )
    risk = (
        (df["amount"] > 8000).astype(int)
        + (df["transaction_frequency"] > 8).astype(int)
        + (df["location_change"] == 1).astype(int)
        + ((df["transaction_hour"] < 5) | (df["transaction_hour"] > 22)).astype(int)
    )
    df["is_fraud"] = (risk >= 2).astype(int)
    return df


def main():
    df = generate_synthetic_data()
    X = df.drop(columns=["is_fraud"])
    y = df["is_fraud"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    rf = RandomForestClassifier(n_estimators=150, random_state=42)
    xgb = XGBClassifier(n_estimators=200, learning_rate=0.05, max_depth=5, subsample=0.9, colsample_bytree=0.8)
    iso = IsolationForest(contamination=0.1, random_state=42)

    rf.fit(X_train, y_train)
    xgb.fit(X_train, y_train)
    iso.fit(X_train)

    ensemble = VotingClassifier(estimators=[("rf", rf), ("xgb", xgb)], voting="soft")
    ensemble.fit(X_train, y_train)

    print(classification_report(y_test, ensemble.predict(X_test)))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(ensemble, OUTPUT)


if __name__ == "__main__":
    main()
