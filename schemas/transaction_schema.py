from pydantic import BaseModel
from datetime import datetime
from typing import List


class DepositRequest(BaseModel):
    account_number: str
    pin: str
    amount: float
    
class WithdrawRequest(BaseModel):
    account_number: str
    pin: str
    amount: float
    

class TransactionItem(BaseModel):
    type: str
    amount: float
    balance: float
    timestamp: datetime

class TransactionResponse(BaseModel):
    account_number: str
    total_transactions: int
    transactions: List[TransactionItem]