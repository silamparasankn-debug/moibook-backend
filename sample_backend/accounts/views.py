
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from sample_app.utility import success_response, error_response


def serialize_user(user: User) -> dict:
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
    }


class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Accept email or username in the `username` field for login."""

    def validate(self, attrs):
        login = attrs.get(self.username_field)
        if login and "@" in str(login):
            try:
                user = User.objects.get(email__iexact=login)
                attrs[self.username_field] = user.username
            except User.DoesNotExist:
                pass

        data = super().validate(attrs)
        data["user"] = serialize_user(self.user)
        return data


class EmailTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]
    serializer_class = EmailTokenObtainPairSerializer


# REGISTER API
class RegisterAPI(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")
        first_name = request.data.get("first_name") or request.data.get("fname") or ""
        last_name = request.data.get("last_name") or request.data.get("lname") or ""

        if not email or not password:
            return error_response("Email and password are required", status_code=400)

        if not username:
            # Use the email local-part, fall back to full email if taken.
            username = email.split("@")[0]
            if User.objects.filter(username=username).exists():
                username = email

        if User.objects.filter(username=username).exists():
            return error_response("Username already exists", status_code=400)

        if User.objects.filter(email=email).exists():
            return error_response("Email already exists", status_code=400)

        try:
            validate_password(password)
        except ValidationError as e:
            return error_response(
                "Password validation failed",
                {"password": list(e.messages)},
                status_code=400,
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )

        refresh = RefreshToken.for_user(user)
        data = {
            "user": serialize_user(user),
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }
        return success_response("User registered successfully", data, status.HTTP_201_CREATED)


class MeAPI(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return success_response("User fetched successfully", serialize_user(request.user))


# LOGOUT API
class LogoutAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        refresh_token = request.data.get("refresh")
        if not refresh_token:
            return error_response("Refresh token is required", status_code=400)
        try:
            token = RefreshToken(refresh_token)
            if str(token["user_id"]) != str(request.user.id):
                return error_response("Invalid refresh token", status_code=401)
            token.blacklist()
            return success_response("Logout successful")
        except TokenError:
            return error_response("Invalid or expired refresh token", status_code=401)
