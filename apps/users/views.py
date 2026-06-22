from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.users.selectors import get_all_users, get_user_by_id
from apps.users.serializers import (
    ChangePasswordSerializer, UserDetailSerializer,
    UserListSerializer, UserUpdateSerializer,
)
from apps.users.services import change_password, update_user
from common.permissions import IsAdmin


class UserViewSet(GenericViewSet):
    permission_classes = [IsAuthenticated, IsAdmin]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    @extend_schema(summary="Barcha userlar", responses={200: UserListSerializer(many=True)}, tags=["Users"])
    def list(self, request):
        users = get_all_users()
        return Response(UserListSerializer(users, many=True).data)

    @extend_schema(summary="User detail", responses={200: UserDetailSerializer}, tags=["Users"])
    def retrieve(self, request, pk=None):
        user = get_user_by_id(pk)
        return Response(UserDetailSerializer(user).data)

    @extend_schema(
        summary="Mening profilim",
        request={"multipart/form-data": UserUpdateSerializer},
        responses={200: UserDetailSerializer},
        tags=["Users"],
    )
    @action(detail=False, methods=["get", "patch"], permission_classes=[IsAuthenticated])
    def me(self, request):
        if request.method == "GET":
            return Response(UserDetailSerializer(request.user).data)
        serializer = UserUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["avatar"] = request.FILES.get("avatar")
        user = update_user(user=request.user, **data)
        return Response(UserDetailSerializer(user).data)

    @extend_schema(
        summary="Parol o'zgartirish",
        request=ChangePasswordSerializer,
        responses={200: None},
        tags=["Users"],
    )
    @action(detail=False, methods=["post"], permission_classes=[IsAuthenticated], url_path="change-password")
    def change_password(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        change_password(user=request.user, **serializer.validated_data)
        return Response({"detail": "Parol o'zgartirildi."})
