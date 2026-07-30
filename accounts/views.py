from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from .serializers import SignupSerializer,LoginSerializer,UserProfileSerializer


from .services import (
    create_user,
    login_user,
    get_user
)

class SignupAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):

        serializer = SignupSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = create_user(validated_data=serializer.validated_data)

        return Response(
            {
                "message":"User created successfully"
            }
        )
class LoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        data = login_user(username=serializer.validated_data["username"],
                   password=serializer.validated_data["password"]
                   )

        return Response(
            {
                "message":"Login successfully",
                "access":data["access"],
                "refresh":data["refresh"]
            }
        )

class UserProfileAPIView(APIView):
    def get(self,request):

        user = get_user(request.user.username)

        return Response(
            {
                "message": "user fetched successfuly",
                "data":UserProfileSerializer(user).data
            }
        )