import asyncio
import json
import random
from datetime import datetime

from aiokafka import AIOKafkaProducer

from app.core.config import get_settings

settings = get_settings()


async def produce_transactions():
    producer = AIOKafkaProducer(bootstrap_servers=settings.kafka_bootstrap_servers)
    await producer.start()
    try:
        while True:
            event = {
                "user_id": "00000000-0000-0000-0000-000000000001",
                "amount": round(random.uniform(10, 20000), 2),
                "location": random.choice(["NY", "LA", "TX", "SF", "LDN"]),
                "timestamp": datetime.utcnow().isoformat(),
            }
            await producer.send_and_wait(settings.kafka_topic, json.dumps(event).encode("utf-8"))
            await asyncio.sleep(2)
    finally:
        await producer.stop()


if __name__ == "__main__":
    asyncio.run(produce_transactions())
