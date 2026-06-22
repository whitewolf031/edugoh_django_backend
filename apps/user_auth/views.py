from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.user_auth.serializers import (
    AuthResponseSerializer, LoginSerializer,
    LogoutSerializer, RefreshResponseSerializer,
    RefreshSerializer, RegisterSerializer,
)
from apps.user_auth.services import login_user, logout_user, refresh_access_token, register_user


class RegisterView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Ro'yxatdan o'tish",
        request=RegisterSerializer,
        responses={201: AuthResponseSerializer},
        tags=["Auth"],
    )
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user, tokens = register_user(**serializer.validated_data)
        return Response({
            "user": {
                "id":       user.id,
                "fullname": user.fullname,
                "phone":    user.phone,
                "role":     user.role,
            },
            "access":  tokens["access"],
            "refresh": tokens["refresh"],
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Kirish",
        request=LoginSerializer,
        responses={200: AuthResponseSerializer},
        tags=["Auth"],
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user, tokens = login_user(**serializer.validated_data)
        return Response({
            "user": {
                "id":       user.id,
                "fullname": user.fullname,
                "phone":    user.phone,
                "role":     user.role,
            },
            "access":  tokens["access"],
            "refresh": tokens["refresh"],
        })


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary="Chiqish",
        request=LogoutSerializer,
        responses={205: None},
        tags=["Auth"],
    )
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        logout_user(refresh_token=serializer.validated_data["refresh"])
        return Response({"detail": "Chiqildi."}, status=status.HTTP_205_RESET_CONTENT)


class RefreshView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Token yangilash",
        request=RefreshSerializer,
        responses={200: RefreshResponseSerializer},
        tags=["Auth"],
    )
    def post(self, request):
        serializer = RefreshSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = refresh_access_token(refresh=serializer.validated_data["refresh"])
        return Response(data)
