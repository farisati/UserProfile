from django.urls import path
from .views import *
from rest_framework.authtoken.views import obtain_auth_token


urlpatterns = [
    
    path('register/', RegisterView.as_view(), name="register"),
    path('login/', LoginView.as_view(), name='login'),
    
    path("users/", UserListCreateView.as_view(), name="users"), 
    path('users/<int:id>/', UserDetailUpdateDeleteView.as_view(), name='user-detail-update-delete'),
]
