from datetime import datetime


def build_features(amount: float, transaction_frequency: float, location_change: int, timestamp: datetime, spending_pattern: float):
    return {
        "amount": amount,
        "transaction_frequency": transaction_frequency,
        "location_change": location_change,
        "transaction_hour": timestamp.hour,
        "spending_pattern": spending_pattern,
    }
