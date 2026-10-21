from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import RegisterSerializer

from rest_framework_simplejwt.tokens import RefreshToken

from .models import EmailOtp
from .utils import generate_otp, send_otp_email
from django.contrib.auth.models import User

from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.tokens import default_token_generator

from django.conf import settings
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.core.mail import send_mail


from django.contrib.auth.hashers import make_password



from google.auth.transport import requests as google_requests
from google.oauth2 import id_token
from django.utils.text import slugify
from rest_framework.permissions import AllowAny
# Create your views here.

@api_view(['POST'])
def RegisterUser(request):
    serializer=RegisterSerializer(data=request.data)

    if serializer.is_valid():
        user=serializer.save()
        otp=generate_otp()
        EmailOtp.objects.create(
            user=user,
            otp=otp
        )
        send_otp_email(user.email,otp)
        
        return Response(
            {"message": "Registration successful. OTP sent to your email."},
            status=200
        )
        
    return Response(serializer.errors,status=400)

@api_view(['POST'])
def Verify_otp(request):
    
    # Get the username and OTP from frontend or from postman
    username=request.data.get('username')
    otp=request.data.get('otp')

    try:
        # Find the user and their OTP in dataase currenty enter 
        user=User.objects.get(username=username)
        otp_record=EmailOtp.objects.filter(
            user=user,
            is_verified=False
        ).latest('created')
        
        # Handle missing users or OTPs
    except (User.DoesNotExist ,EmailOtp.DoesNotExist):
        return Response(
            {"error": "Invalid username or OTP"},
            status=400
        )
    
    # Check whether the account is already active
    if user.is_active:
        return Response(
            {"error": "Account is already verified"},
            status=400
        )
    
    #Check whether the OTP is correct
    
    if otp_record.otp != otp:
        return Response(
            {"error": "Invalid OTP"},
            status=400
        )
        
    # Check whether the OTP has expired
    
    if timezone.now() - otp_record.created > timedelta(minutes=10):
        return Response(
            {"error": "OTP has expired. Please request a new one."},
            status=400
        )
    
    # Mark the OTP as used
    otp_record.is_verified=True
    otp_record.save()
    
    # Activate the user account
    user.is_active=True
    user.save()
    
    # Send the success response
    return Response(
        {"message": "Email verified successfully. You can now log in."},
        status=200
    )
    
    
@api_view(['POST'])
def resend_otp(request):
    username=request.data.get('username')
    try:
        user=User.objects.get(username=username)
    except(User.DoesNotExist):
        return Response(
            {"error": "User not found"},
            status=400
        )
    
    if user.is_active:
        return Response(
            {"error": "Account is already verified"},
            status=400
        )
    
    EmailOtp.objects.filter(
        user=user,
        is_verified=False
    ).update(is_verified=True)

    otp=generate_otp()
    email=user.email
    
    EmailOtp.objects.create(
        user=user,
        otp=otp
    )
    send_otp_email(email,otp)
    
    return Response(
        {"message": "A new OTP has been sent to your email"},
        status=200
    )
    
    
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def Protected_view(request):
    return Response({
        'message':'you are authenticated !',
        'username':request.user.username
    })
    
    
@api_view(['POST'])
def LogoutUser(request):
    try:
        refresh_token=request.data.get('refresh')
        token=RefreshToken(refresh_token)
        token.blacklist()
        
        return Response({'message':'logout successfully '},
                        status=200)
    except Exception:
        return Response({
            "error": "Invalid refresh token"},
            status=400
        )
        
@api_view(['POST'])
def forgot_password(request):
    email=request.data.get('email')
    
    try:
        user=User.objects.get(email=email,is_active=True)

    except(User.DoesNotExist):
        return Response(
            {"message": "If the account exists, a reset link will be sent."},
            status=200
        )
        
    uid=urlsafe_base64_encode(force_bytes(user.pk))
    token=default_token_generator.make_token(user)

    reset_link=(f"http://localhost:5173/reset-password/{uid}/{token}")
    
    send_mail(
        "Reset Your Password",
        f"Click this link to reset your password:\n\n{reset_link}",
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
    )
    
    return Response(
        {"message": "If the account exists, a reset link will be sent."},
        status=200
    )
    
@api_view(['POST'])
def reset_password(request):
    uid=request.data.get('uid')
    token=request.data.get('token')
    new_password=request.data.get('new_password')

    if not uid or not token or not new_password :
        return Response(
            {"error": "All fields are required"},
            status=400
        )
        
    try:
        user_id=urlsafe_base64_decode(uid).decode()
        user=User.objects.get(pk=user_id,is_active=True)

    except (User.DoesNotExist ,ValueError,TypeError):
        return Response(
            {"error": "Invalid reset link"},
            status=400
        )
    
    if not default_token_generator.check_token(user,token):
        return Response(
            {"error": "Invalid or expired reset link"},
            status=400
        )
    
    user.set_password(new_password)
    user.save()
    
    return Response(
        {"message": "Password reset successfully"},
        status=200
    )
    
    
    

@api_view(['POST'])
@permission_classes([AllowAny])
def google_login(request):
    credential = request.data.get('credential')

    if not credential:
        return Response(
            {"error": "Google credential is required"},
            status=400
        )

    try:
        google_user = id_token.verify_oauth2_token(
            credential,
            google_requests.Request(),
            settings.GOOGLE_CLIENT_ID
        )

    except ValueError:
        return Response(
            {"error": "Invalid or expired Google credential"},
            status=400
        )

    email = google_user.get('email')
    email_verified = google_user.get('email_verified', False)

    if not email or not email_verified:
        return Response(
            {"error": "A verified Google email is required"},
            status=400
        )

    user = User.objects.filter(email__iexact=email).first()

    if user:
        if not user.is_active:
            return Response(
                {"error": "Please verify your account first"},
                status=403
            )

    else:
        first_name = google_user.get('given_name', '')
        base_username = slugify(email.split('@')[0]) or 'google_user'
        username = base_username
        counter = 1

        while User.objects.filter(username=username).exists():
            username = f"{base_username}_{counter}"
            counter += 1

        user = User.objects.create_user(
            username=username,
            email=email,
            first_name=first_name
        )
        user.set_unusable_password()
        user.save()

    refresh = RefreshToken.for_user(user)

    return Response(
        {
            "message": "Google login successful",
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        },
        status=200
    )
