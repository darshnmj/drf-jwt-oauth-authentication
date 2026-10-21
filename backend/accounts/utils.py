
# import random
import secrets
from django.core.mail import send_mail

# def generateOtp():
#     return  str(random(100000,900000))

def generate_otp():
    return str(secrets.randbelow(900000)+100000)


def send_otp_email(email,otp):
    send_mail(
        'Verify Your Email - AuthSystem',
        f'Your OTP is {otp}. It expires in 5 minutes.',
        None,
        [email],
    )
    