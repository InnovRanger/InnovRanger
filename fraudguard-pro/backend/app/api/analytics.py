from datetime import datetime, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.transaction import Transaction

router = APIRouter(tags=["analytics"])


@router.get("/analytics")
def get_analytics(db: Session = Depends(get_db), _=Depends(require_roles("admin", "analyst"))):
    fraud_count = db.query(func.count(Transaction.transaction_id)).filter(Transaction.status == "fraud").scalar() or 0
    legit_count = db.query(func.count(Transaction.transaction_id)).filter(Transaction.status == "legitimate").scalar() or 0

    since = datetime.utcnow() - timedelta(days=7)
    trend_rows = (
        db.query(func.date(Transaction.timestamp), func.count(Transaction.transaction_id))
        .filter(Transaction.timestamp >= since)
        .group_by(func.date(Transaction.timestamp))
        .all()
    )

    location_rows = (
        db.query(Transaction.location, func.avg(Transaction.risk_score))
        .group_by(Transaction.location)
        .order_by(func.avg(Transaction.risk_score).desc())
        .limit(5)
        .all()
    )

    return {
        "fraud_vs_legitimate": {"fraud": fraud_count, "legitimate": legit_count},
        "fraud_trend": [{"date": str(d), "count": c} for d, c in trend_rows],
        "high_risk_locations": [{"location": l, "risk": float(r)} for l, r in location_rows],
    }
