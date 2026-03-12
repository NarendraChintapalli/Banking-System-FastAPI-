from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from schemas.admin_schema import AdminLogin
from services.admin_service import (
    admin_login,
    get_all_accounts,
    get_total_balance,
    delete_account
)
from services.auth_service import create_admin_token, admin_auth
from database.db import get_db

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

# ✅ ADMIN LOGIN (NO AUTH REQUIRED)
@router.post("/login")
def admin_login_api(data: AdminLogin):
    if not admin_login(data.username, data.password):
        raise HTTPException(401, "Invalid admin credentials")
    token = create_admin_token()
    return {
        "access_token": token,
        "token_type": "bearer"
    }


# ✅ VIEW ALL ACCOUNTS (PROTECTED)
@router.get("/accounts")
def view_all_accounts(db: Session = Depends(get_db),auth = Depends(admin_auth)):
    accounts = get_all_accounts(db)
    return accounts


# ✅ TOTAL BANK BALANCE (PROTECTED)
@router.get("/total-balance")
def total_balance(db: Session = Depends(get_db),auth = Depends(admin_auth)):
    total = get_total_balance(db)
    return {
        "bank_total_balance": total,
        "currency": "INR"
    }


# ✅ DELETE ACCOUNT (PROTECTED)
@router.delete("/account/{account_number}")
def delete_account_api(account_number: str,db: Session = Depends(get_db),auth = Depends(admin_auth)):
    deleted = delete_account(db, account_number)
    if not deleted:
        raise HTTPException(404, "Account not found")
    return {"message": "Account deleted successfully"}