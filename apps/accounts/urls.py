from django.urls import path, include
from rest_framework_simplejwt.views import (TokenObtainPairView, TokenBlacklistView)
from djoser.views import UserViewSet

urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('logout/', TokenBlacklistView.as_view(), name='logout'),
    path('register/', UserViewSet.as_view({'post': 'create'}), name='register'),

    path('', include('djoser.urls')),
    path('', include('djoser.urls.jwt')),
]