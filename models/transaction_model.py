from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database.db import Base
from datetime import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    account_number = Column(
        String,
        ForeignKey("accounts.account_number")
    )
    type = Column(String)
    amount = Column(Float)
    balance = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

    # ⭐ BACK RELATION
    account = relationship(
        "Account",
        back_populates="transactions"
    )