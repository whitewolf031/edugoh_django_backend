from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.centres.filters import CentreFilter
from apps.centres.selectors import get_all_centres, get_centre_by_id, get_centres_by_owner
from apps.centres.serializers import (
    CentreCreateSerializer, CentreDetailSerializer,
    CentreListSerializer, CentreUpdateSerializer,
)
from apps.centres.services import create_centre, delete_centre, toggle_like, update_centre
from common.pagination import CustomPagination


class CentreViewSet(GenericViewSet):
    pagination_class = CustomPagination
    filterset_class = CentreFilter
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [AllowAny()]
        return [IsAuthenticated()]

    @extend_schema(summary="Markazlar ro'yxati", responses={200: CentreListSerializer(many=True)}, tags=["Centres"])
    def list(self, request):
        centres = get_all_centres(status="approved")
        page = self.paginate_queryset(centres)
        return self.get_paginated_response(CentreListSerializer(page, many=True).data)

    @extend_schema(summary="Markaz detail", responses={200: CentreDetailSerializer}, tags=["Centres"])
    def retrieve(self, request, pk=None):
        centre = get_centre_by_id(pk)
        return Response(CentreDetailSerializer(centre).data)

    @extend_schema(
        summary="Markaz yaratish",
        request={"multipart/form-data": CentreCreateSerializer},
        responses={201: CentreDetailSerializer},
        tags=["Centres"],
    )
    def create(self, request):
        serializer = CentreCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["logo"] = request.FILES.get("logo")
        centre = create_centre(owner=request.user, **data)
        return Response(CentreDetailSerializer(centre).data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary="Markaz yangilash",
        request={"multipart/form-data": CentreUpdateSerializer},
        responses={200: CentreDetailSerializer},
        tags=["Centres"],
    )
    def update(self, request, pk=None):
        serializer = CentreUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        data["logo"] = request.FILES.get("logo")
        centre = update_centre(centre_id=pk, user=request.user, **data)
        return Response(CentreDetailSerializer(centre).data)

    @extend_schema(summary="Markaz o'chirish", responses={204: None}, tags=["Centres"])
    def destroy(self, request, pk=None):
        delete_centre(centre_id=pk, user=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)

    @extend_schema(summary="Like bosish", responses={200: None}, tags=["Centres"])
    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated])
    def like(self, request, pk=None):
        result = toggle_like(user=request.user, centre_id=pk)
        return Response(result)

    @extend_schema(summary="Mening markazlarim", responses={200: CentreListSerializer(many=True)}, tags=["Centres"])
    @action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def my(self, request):
        centres = get_centres_by_owner(request.user)
        return Response(CentreListSerializer(centres, many=True).data)
