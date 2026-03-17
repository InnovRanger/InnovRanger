from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionOut
from app.services.fraud_engine import fraud_engine

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.get("", response_model=list[TransactionOut])
def list_transactions(db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user.role in {"admin", "analyst"}:
        return db.query(Transaction).order_by(Transaction.timestamp.desc()).limit(200).all()
    return db.query(Transaction).filter(Transaction.user_id == user.user_id).order_by(Transaction.timestamp.desc()).limit(200).all()


@router.post("", response_model=TransactionOut)
def create_transaction(payload: TransactionCreate, db: Session = Depends(get_db), _=Depends(get_current_user)):
    prediction = fraud_engine.predict(payload.amount, 1.0, 0, 1.0)
    status = "fraud" if prediction["is_fraud"] else "legitimate"
    tx = Transaction(user_id=payload.user_id, amount=payload.amount, location=payload.location, risk_score=prediction["risk_score"], status=status)
    db.add(tx)
    db.commit()
    db.refresh(tx)
    return tx
