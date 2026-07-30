from rest_framework import serializers
from django.contrib.auth.models import User

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "password",
            "email"
        ]

        extra_kwargs = {
            "password":{"write_only":True}
        }

    def validate_username(self, value):
        if len(value)<=3:
            raise serializers.ValidationError(
                "letter must be greater than 3"
            )

        if len(value) >= 20:
            raise serializers.ValidationError(
                "Username must be less than 20"
            )

        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                 "Email is already registered."
            )
        return value
    

    def validate_password(self, value):
        if len(value)<8:
            raise serializers.ValidationError(
                "Password must be at least 8 characters."
            )

        return value
    
    
    def validate_full_name(self,value):
        if len(value.strip()) <2:
            raise serializers.ValidationError(
                "First name must be at least 2 characters."
            )

        return value

    def validate_last_name(self,value):
        if len(value.strip()) <2:
            raise serializers.ValidationError(
                "First name must be at least 2 characters."
                    )
        return value
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only = True)

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "first_name",
            "last_name",
            "email"
        ]

