from sqlalchemy.orm import Session
from models.transaction_model import Transaction

def get_transactions(db: Session, account_number: str):
    txns = db.query(Transaction)\
        .filter(Transaction.account_number == account_number)\
        .order_by(Transaction.id.desc())\
        .all()

    if not txns:
        return None

    return {
        "account_number": account_number,
        "total_transactions": len(txns),
        "transactions": txns
    }