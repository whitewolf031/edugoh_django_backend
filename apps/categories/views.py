from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.categories.selectors import get_all_categories, get_category_by_id
from apps.categories.serializers import CategoryCreateSerializer, CategorySerializer
from apps.categories.services import create_category, delete_category, update_category
from common.permissions import IsAdmin


class CategoryViewSet(GenericViewSet):

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAuthenticated(), IsAdmin()]

    @extend_schema(summary="Kategoriyalar ro'yxati", responses={200: CategorySerializer(many=True)}, tags=["Categories"])
    def list(self, request):
        categories = get_all_categories()
        return Response(CategorySerializer(categories, many=True).data)

    @extend_schema(summary="Kategoriya detail", responses={200: CategorySerializer}, tags=["Categories"])
    def retrieve(self, request, pk=None):
        category = get_category_by_id(pk)
        return Response(CategorySerializer(category).data)

    @extend_schema(summary="Kategoriya yaratish", request=CategoryCreateSerializer, responses={201: CategorySerializer}, tags=["Categories"])
    def create(self, request):
        serializer = CategoryCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        category = create_category(**serializer.validated_data)
        return Response(CategorySerializer(category).data, status=status.HTTP_201_CREATED)

    @extend_schema(summary="Kategoriya yangilash", request=CategoryCreateSerializer, responses={200: CategorySerializer}, tags=["Categories"])
    def update(self, request, pk=None):
        serializer = CategoryCreateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        category = update_category(category_id=pk, **serializer.validated_data)
        return Response(CategorySerializer(category).data)

    @extend_schema(summary="Kategoriya o'chirish", responses={204: None}, tags=["Categories"])
    def destroy(self, request, pk=None):
        delete_category(category_id=pk)
        return Response(status=status.HTTP_204_NO_CONTENT)
