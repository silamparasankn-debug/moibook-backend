from django.urls import path

from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenRefreshView

from .views import EmailTokenObtainPairView, RegisterAPI, LogoutAPI, MeAPI


class PublicTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]


urlpatterns = [

    # Registration
    path(
        'register/',
        RegisterAPI.as_view(),
        name='register'
    ),

    # Login (email or username)
    path(
        'login/',
        EmailTokenObtainPairView.as_view(),
        name='login'
    ),

    # Refresh token
    path(
        'token/refresh/',
        PublicTokenRefreshView.as_view(),
        name='token-refresh'
    ),

    # Current user
    path(
        'me/',
        MeAPI.as_view(),
        name='me'
    ),

    # Logout
    path(
        'logout/',
        LogoutAPI.as_view(),
        name='logout'
    ),

]
