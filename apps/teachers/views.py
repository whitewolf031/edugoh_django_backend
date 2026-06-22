from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.centres.selectors import get_centre_by_id
from apps.teachers.selectors import get_all_teachers, get_teacher_by_id, get_teachers_by_centre
from apps.teachers.serializers import (
    TeacherCreateSerializer, TeacherDetailSerializer,
    TeacherListSerializer, TeacherUpdateSerializer,
)
from apps.teachers.services import create_teacher, delete_teacher, update_teacher
from common.pagination import CustomPagination


class TeacherViewSet(GenericViewSet):
    pagination_class = CustomPagination
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAuthenticated()]

    @extend_schema(
        summary="O'qituvchilar ro'yxati",
        responses={200: TeacherListSerializer(many=True)},
        tags=["Teachers"],
    )
    def list(self, request):
        centre_id = request.query_params.get("centre_id")
        teachers = get_teachers_by_centre(centre_id) if centre_id else get_all_teachers()
        page = self.paginate_queryset(teachers)
        return self.get_paginated_response(TeacherListSerializer(page, many=True).data)

    @extend_schema(
        summary="O'qituvchi detail",
        responses={200: TeacherDetailSerializer},
        tags=["Teachers"],
    )
    def retrieve(self, request, pk=None):
        teacher = get_teacher_by_id(pk)
        return Response(TeacherDetailSerializer(teacher).data)

    @extend_schema(
        summary="O'qituvchi qo'shish",
        request={"multipart/form-data": TeacherCreateSerializer},
        responses={201: TeacherDetailSerializer},
        tags=["Teachers"],
    )
    def create(self, request):
        serializer = TeacherCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["avatar"] = request.FILES.get("avatar")
        centre = get_centre_by_id(data.pop("centre_id"))
        teacher = create_teacher(centre=centre, **data)
        return Response(TeacherDetailSerializer(teacher).data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary="O'qituvchi yangilash",
        request={"multipart/form-data": TeacherUpdateSerializer},
        responses={200: TeacherDetailSerializer},
        tags=["Teachers"],
    )
    def update(self, request, pk=None):
        serializer = TeacherUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["avatar"] = request.FILES.get("avatar")
        teacher = update_teacher(teacher_id=pk, user=request.user, **data)
        return Response(TeacherDetailSerializer(teacher).data)

    @extend_schema(
        summary="O'qituvchi o'chirish",
        responses={204: None},
        tags=["Teachers"],
    )
    def destroy(self, request, pk=None):
        delete_teacher(teacher_id=pk, user=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
