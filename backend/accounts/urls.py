
from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.RegisterUser,name='register'),
    path('protected/',views.Protected_view,name='protected-view'),
    path('logout/',views.LogoutUser,name='logout'),
    
    path('verify-otp/',views.Verify_otp,name='verify-otp'),
    path('resend-otp/',views.resend_otp,name='resend-otp'),
    path('forgot-password/',views.forgot_password,name='forgot-password'),
    path('reset-password/',views.reset_password,name='reset-password'),
    path('google-login/', views.google_login, name='google_login'),
]
