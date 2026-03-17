import asyncio
import json

from aiokafka import AIOKafkaConsumer

from app.core.config import get_settings
from app.db.session import SessionLocal
from app.models.alert import FraudAlert
from app.models.transaction import Transaction
from app.services.fraud_engine import fraud_engine

settings = get_settings()


async def consume_transactions():
    consumer = AIOKafkaConsumer(
        settings.kafka_topic,
        bootstrap_servers=settings.kafka_bootstrap_servers,
        group_id="fraudguard-consumer",
    )
    await consumer.start()
    try:
        async for msg in consumer:
            payload = json.loads(msg.value.decode("utf-8"))
            prediction = fraud_engine.predict(payload["amount"], 1.0, 1, 1.0)

            db = SessionLocal()
            tx = Transaction(
                user_id=payload["user_id"],
                amount=payload["amount"],
                location=payload["location"],
                risk_score=prediction["risk_score"],
                status="fraud" if prediction["is_fraud"] else "legitimate",
            )
            db.add(tx)
            db.commit()
            db.refresh(tx)

            if prediction["risk_score"] > 0.8:
                alert = FraudAlert(transaction_id=tx.transaction_id, risk_score=prediction["risk_score"], reason=prediction["reason"])
                db.add(alert)
                db.commit()
            db.close()
    finally:
        await consumer.stop()


if __name__ == "__main__":
    asyncio.run(consume_transactions())
