import random

import redis

from app.core.config import get_settings
from app.services.email_service import send_email

settings = get_settings()
redis_client = redis.from_url(settings.redis_url, decode_responses=True)


def generate_otp(email: str) -> str:
    otp = f"{random.randint(0, 999999):06d}"
    redis_client.setex(f"otp:{email}", settings.otp_expire_seconds, otp)
    send_email(email, "FraudGuard OTP", f"Your OTP is {otp}. It expires in 5 minutes.")
    return otp


def verify_otp(email: str, otp: str) -> bool:
    key = f"otp:{email}"
    expected = redis_client.get(key)
    if expected == otp:
        redis_client.delete(key)
        return True
    return False
