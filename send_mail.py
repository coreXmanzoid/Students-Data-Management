import smtplib
from random import randint
from dotenv import load_dotenv
import os
load_dotenv()
# i don't know why this  error is coming why i going to convert it into a string. but it is working. so chatgpt 😉
my_email = str(os.getenv("MY_EMAIL"))
password = str(os.getenv("password"))
OTP = None
class OTPClass:
    def __init__(self) -> None:
        pass
    def send_email(self, useremail :str) -> bool:
        global OTP
        OTP  = f"S-{randint(100000, 999999)}"
        self.code = f"Your confirmation code for Successful sign in to our account is \n{OTP}\nPut this OTP in our vebsite to confirm your email.\nBut if you don't created it, ignore this mail. Your data is safe.\nPowered by : CoreXManzoid"
        """Return True if email send successfully or an exception if there is an error"""
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user= my_email, password= password)
            connection.sendmail(from_addr= my_email, to_addrs= useremail,
                                msg=f"Subject:Confirmation Verification Code for CoreXManzoid\n\n{self.code}")
            return True
    def verify_OTP(self, userOTP: str) -> bool:
        """Return true if the user otp match with that otp that is send on email."""
        if userOTP == OTP:
            return True
        else:
            return False