from django.contrib.auth.models import User
from rest_framework.exceptions import ValidationError
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

def create_user(validated_data):
    return User.objects.create_user(
        username=validated_data["username"],
        email=validated_data["email"],
        first_name=validated_data["first_name"],
        last_name = validated_data["last_name"],
        password=validated_data["password"]
    )

def login_user(username,password):
    
    user = authenticate(
        username=username,
        password=password
    )

    if user is None:
        raise ValidationError("Invalid username or password.")

    refresh = RefreshToken.for_user(user)

    return {
        "user":user.first_name,
        "refresh": str(refresh),
        "access": str(refresh.access_token)
    }

def get_user(username):
    return User.objects.get(username=username)
