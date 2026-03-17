from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.alert import FraudAlert

router = APIRouter(tags=["alerts"])


@router.get("/alerts")
def list_alerts(db: Session = Depends(get_db), _=Depends(require_roles("admin", "analyst"))):
    alerts = db.query(FraudAlert).order_by(FraudAlert.created_at.desc()).limit(200).all()
    return alerts
