from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile
from django.contrib.auth import authenticate
from rest_framework import generics

# Serializer for user registration
class RegistrationSerializer(serializers.ModelSerializer):
    fullname = serializers.CharField(write_only=True)
    mobile = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'fullname', 'mobile']

    def create(self, validated_data):
        username = validated_data['username']
        email = validated_data.get('email')
        password = validated_data['password']
        fullname = validated_data['fullname']
        mobile = validated_data['mobile']

        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user, fullname=fullname, mobile=mobile)
        return user


# Serializer for login
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Incorrect Credentials")


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)
    fullname = serializers.CharField()  # editable, comes from UserProfile
    mobile = serializers.CharField()    # editable, comes from UserProfile

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'fullname', 'mobile']

class UserDetailView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
   
    lookup_field = 'id'  # must match <int:id> in urls.py
    
class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', required=False)
    email = serializers.EmailField(source='user.email', required=False)
    fullname = serializers.CharField(required=False)
    mobile = serializers.CharField(required=False)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'fullname', 'mobile']

    def update(self, instance, validated_data):
        # Extract nested user data (username, email)
        user_data = validated_data.pop('user', {})
        username = user_data.get('username')
        email = user_data.get('email')

        # Update related User model
        if username:
            instance.user.username = username
        if email:
            instance.user.email = email
        instance.user.save()

        # Update UserProfile fields
        instance.fullname = validated_data.get('fullname', instance.fullname)
        instance.mobile = validated_data.get('mobile', instance.mobile)
        instance.save()

        return instance