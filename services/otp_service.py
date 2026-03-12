import random
import time

otp_storage = {}   # {account_number: {otp, expiry}}

OTP_EXPIRY_SECONDS = 120


def generate_otp(account_number: str):
    otp = str(random.randint(100000, 999999))

    otp_storage[account_number] = {
        "otp": otp,
        "expiry": time.time() + OTP_EXPIRY_SECONDS
    }

    print(f"OTP for {account_number}: {otp}")   # simulate email

    return otp


def verify_otp(account_number: str, user_otp: str):
    record = otp_storage.get(account_number)

    if not record:
        return False, "OTP not requested"

    if time.time() > record["expiry"]:
        del otp_storage[account_number]
        return False, "OTP expired"

    if record["otp"] != user_otp:
        return False, "Invalid OTP"

    del otp_storage[account_number]
    return True, "OTP verified"