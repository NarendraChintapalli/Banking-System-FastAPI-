from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from random import randint
from datetime import datetime

from database.db import get_db
from models.account_model import Account
from models.transaction_model import Transaction

from schemas.account_schema import (
    AccountCreate,
    RequestOTP,
    UnlockAccountOTP,
    ChangePIN
)

from schemas.transaction_schema import DepositRequest, WithdrawRequest

from services.account_service import (
    get_balance,
    request_otp,
    unlock_account_with_otp,
    change_pin_with_otp
)

from services.transaction_service import get_transactions


router = APIRouter(
    prefix="",
    tags=["Accounts"]
)


# Create Account
@router.post("/accounts")
def create_account(account: AccountCreate, db: Session = Depends(get_db)):

    acc_no = "9640" + str(randint(100000, 999999))

    new_account = Account(
        account_number=acc_no,
        name=account.name,
        email=account.email,
        pin=account.pin,
        balance=0,
        failed_attempts=0,
        is_locked=False
    )

    db.add(new_account)
    db.commit()

    return {
        "message": "Account created successfully",
        "account_number": acc_no
    }


# Deposit
@router.post("/deposit")
def deposit_money(data: DepositRequest, db: Session = Depends(get_db)):

    account = db.query(Account).filter(
        Account.account_number == data.account_number
    ).first()

    if not account:
        return {"error": "Account not found"}

    if account.is_locked:
        return {"error": "Account is locked"}

    if account.pin != data.pin:
        account.failed_attempts += 1

        if account.failed_attempts >= 3:
            account.is_locked = True

        db.commit()
        return {"error": "Incorrect PIN"}

    if data.amount <= 0:
        return {"error": "Amount must be greater than 0"}

    account.failed_attempts = 0
    account.balance += data.amount

    transaction = Transaction(
        account_number=account.account_number,
        type="deposit",
        amount=data.amount,
        balance=account.balance,
        timestamp=datetime.utcnow()
    )

    db.add(transaction)
    db.commit()

    return {
        "message": "Deposit successful",
        "new_balance": account.balance
    }


# Withdraw
@router.post("/withdraw")
def withdraw_money(data: WithdrawRequest, db: Session = Depends(get_db)):

    account = db.query(Account).filter(
        Account.account_number == data.account_number
    ).first()

    if not account:
        return {"error": "Account not found"}

    if account.is_locked:
        return {"error": "Account is locked"}

    if account.pin != data.pin:
        account.failed_attempts += 1

        if account.failed_attempts >= 3:
            account.is_locked = True

        db.commit()

        if account.is_locked:
            return {"error": "Account is locked"}

        return {"error": "Incorrect PIN"}

    if data.amount <= 0:
        return {"error": "Amount must be greater than 0"}

    if data.amount > account.balance:
        return {"error": "Insufficient balance"}

    account.failed_attempts = 0
    account.balance -= data.amount

    transaction = Transaction(
        account_number=account.account_number,
        type="withdraw",
        amount=data.amount,
        balance=account.balance,
        timestamp=datetime.utcnow()
    )

    db.add(transaction)
    db.commit()

    return {
        "message": "Withdrawal successful",
        "new_balance": account.balance
    }


# Balance
@router.get("/balance/{account_number}")
def balance(account_number: str, db: Session = Depends(get_db)):

    result = get_balance(db, account_number)

    if not result:
        raise HTTPException(status_code=404, detail="Account not found")

    return result


# Transactions
@router.get("/transactions/{acc_num}")
def transactions(acc_num: str, db: Session = Depends(get_db)):

    account = db.query(Account).filter(
        Account.account_number == acc_num
    ).first()

    if not account:
        return {"error": "Account not found"}

    result = get_transactions(db, account.account_number)

    if not result:
        raise HTTPException(404, "No transactions found")

    return result


# Request OTP
@router.post("/request-otp")
def request_otp_api(data: RequestOTP, db: Session = Depends(get_db)):

    result = request_otp(db, data.account_number)

    if not result:
        raise HTTPException(404, "Account not found")

    return result


# Unlock Account
@router.post("/unlock-account")
def unlock_account_api(data: UnlockAccountOTP, db: Session = Depends(get_db)):

    result = unlock_account_with_otp(db, data.account_number, data.otp)

    if result == "not_found":
        raise HTTPException(404, "Account not found")

    if result == "already_unlocked":
        return {"message": "Account already unlocked"}

    if result in ["OTP expired", "Invalid OTP", "OTP not requested"]:
        raise HTTPException(400, result)

    return {"message": "Account unlocked successfully"}


# Change PIN
@router.put("/change-pin")
def change_pin_api(data: ChangePIN, db: Session = Depends(get_db)):

    result = change_pin_with_otp(
        db,
        data.account_number,
        data.otp,
        data.new_pin
    )

    if result == "not_found":
        raise HTTPException(404, "Account not found")

    if result in ["OTP expired", "Invalid OTP", "OTP not requested"]:
        raise HTTPException(400, result)

    if result == "invalid_pin":
        raise HTTPException(400, "PIN must be 4 digits")

    return {"message": "PIN updated successfully"}