from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.centres.selectors import get_centre_by_id
from apps.courses.selectors import get_all_courses, get_course_by_id
from apps.courses.serializers import CourseCreateSerializer, CourseDetailSerializer, CourseListSerializer
from apps.courses.services import create_course, delete_course, update_course
from common.pagination import CustomPagination


class CourseViewSet(GenericViewSet):
    pagination_class = CustomPagination

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAuthenticated()]

    @extend_schema(summary="Kurslar ro'yxati", responses={200: CourseListSerializer(many=True)}, tags=["Courses"])
    def list(self, request):
        centre_id = request.query_params.get("centre_id")
        courses = get_all_courses(centre_id=centre_id)
        page = self.paginate_queryset(courses)
        return self.get_paginated_response(CourseListSerializer(page, many=True).data)

    @extend_schema(summary="Kurs detail", responses={200: CourseDetailSerializer}, tags=["Courses"])
    def retrieve(self, request, pk=None):
        course = get_course_by_id(pk)
        return Response(CourseDetailSerializer(course).data)

    @extend_schema(summary="Kurs yaratish", request=CourseCreateSerializer, responses={201: CourseDetailSerializer}, tags=["Courses"])
    def create(self, request):
        serializer = CourseCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        centre = get_centre_by_id(data.pop("centre_id"))
        course = create_course(centre=centre, **data)
        return Response(CourseDetailSerializer(course).data, status=status.HTTP_201_CREATED)

    @extend_schema(summary="Kurs yangilash", request=CourseCreateSerializer, responses={200: CourseDetailSerializer}, tags=["Courses"])
    def update(self, request, pk=None):
        serializer = CourseCreateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        course = update_course(course_id=pk, user=request.user, **serializer.validated_data)
        return Response(CourseDetailSerializer(course).data)

    @extend_schema(summary="Kurs o'chirish", responses={204: None}, tags=["Courses"])
    def destroy(self, request, pk=None):
        delete_course(course_id=pk, user=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
