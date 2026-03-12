from sqlalchemy import Column, String, Float, Integer, Boolean
from sqlalchemy.orm import relationship
from database.db import Base

class Account(Base):
    __tablename__ = "accounts"

    account_number = Column(String, primary_key=True, index=True)
    name = Column(String)
    email = Column(String)
    pin = Column(String)
    balance = Column(Float, default=0)
    failed_attempts = Column(Integer, default=0)
    is_locked = Column(Boolean, default=False)

    # ⭐ CASCADE RELATIONSHIP
    transactions = relationship(
        "Transaction",
        back_populates="account",
        cascade="all, delete"
    )