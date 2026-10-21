from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)

    class  Meta:
        model=User
        fields=['first_name','username','email','password']
    
    def create(self, validated_data):
        user=User.objects.create_user(**validated_data)
        user.is_active=False
        user.save()
        return user
    
    