from pydantic import BaseModel, EmailStr


class AccountCreate(BaseModel):

    name: str
    email: EmailStr
    pin: str
    

class BalanceResponse(BaseModel):
    account: dict
    financials: dict
    
    
class RequestOTP(BaseModel):
    account_number: str

class UnlockAccountOTP(BaseModel):
    account_number: str
    otp: str

class ChangePIN(BaseModel):
    account_number: str
    otp: str
    new_pin: str

