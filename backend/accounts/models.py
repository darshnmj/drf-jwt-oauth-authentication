from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class EmailOtp(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    otp=models.CharField(max_length=6)
    created=models.DateTimeField(auto_now_add=True)
    is_verified=models.BooleanField(default=False)

    def __str__(self):
        return self.user.username