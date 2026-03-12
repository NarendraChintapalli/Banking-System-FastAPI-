ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

def admin_login(username: str, password: str):
    if username != ADMIN_USERNAME or password != ADMIN_PASSWORD:
        return False
    return True
  
  
from models.account_model import Account
def get_all_accounts(db):
    accounts = db.query(Account).all()
    return accounts
  
from sqlalchemy import func
def get_total_balance(db):
    total = db.query(func.sum(Account.balance)).scalar()
    return total or 0
  
  
def delete_account(db, account_number: str):
    account = db.query(Account).filter(Account.account_number == account_number).first()
    if not account:
        return False
    db.delete(account)
    db.commit()
    return True
  
  