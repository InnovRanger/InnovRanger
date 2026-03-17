from fastapi import FastAPI, Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

from app.api import alerts, analytics, auth, fraud, transactions
from app.models.user import Base
from app.db.session import engine

limiter = Limiter(key_func=get_remote_address)
app = FastAPI(title="FraudGuard API")
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(fraud.router)
app.include_router(alerts.router)
app.include_router(analytics.router)


@app.get("/health")
@limiter.limit("30/minute")
def health(_: Request):
    return {"status": "ok"}
