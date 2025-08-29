from django.shortcuts import render

# Create your views here.
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import UserProfile
from .serializers import RegistrationSerializer, LoginSerializer, UserProfileSerializer
from rest_framework.authtoken.models import Token
from rest_framework.views import APIView

# Register API
class RegisterView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer

# Login API
class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data
        token, created = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "username": user.username})


# List all users
class UserListCreateView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


# Retrieve, Update, Delete (Single endpoint)
class UserDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    lookup_field = 'id'
