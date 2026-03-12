from sqlalchemy.orm import Session
from models.account_model import Account

def get_balance(db: Session, account_number: str):
    account = db.query(Account).filter(Account.account_number == account_number).first()

    if not account:
        return None

    return {
        "account_number": account.account_number,
        "account_name": account.name, 
        "available_balance": account.balance,
        "currency": "INR"
      }
    
from services.otp_service import generate_otp

def request_otp(db, account_number: str):

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        return None

    generate_otp(account_number)

    return {
        "message": "OTP sent successfully"
    }   

    
from services.otp_service import verify_otp

def unlock_account_with_otp(db, account_number: str, otp: str):

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        return "not_found"

    if not account.is_locked:
        return "already_unlocked"

    valid, message = verify_otp(account_number, otp)

    if not valid:
        return message

    account.is_locked = False
    account.failed_attempts = 0

    db.commit()

    return "unlocked"
  

def change_pin_with_otp(db, account_number: str, otp: str, new_pin: str):
  
    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        return "not_found"

    valid, message = verify_otp(account_number, otp)

    if not valid:
        return message

    if len(new_pin) != 4 or not new_pin.isdigit():
        return "invalid_pin"

    account.pin = new_pin
    db.commit()

    return "pin_changed"