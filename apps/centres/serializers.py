from rest_framework import serializers
from apps.centres.models import EducationCentre


class CentreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = EducationCentre
        fields = ("id", "title", "address", "logo", "avg_rating", "like_count", "status", "min_price", "created_at")


class CentreDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = EducationCentre
        fields = "__all__"


class CentreCreateSerializer(serializers.Serializer):
    title       = serializers.CharField(max_length=255)
    description = serializers.CharField(required=False, default="")
    address     = serializers.CharField(required=False, default="")
    phone       = serializers.CharField(required=False, default="")
    website     = serializers.URLField(required=False, default="")
    min_price   = serializers.IntegerField(required=False, default=0)
    logo        = serializers.ImageField(required=False)


class CentreUpdateSerializer(serializers.Serializer):
    title       = serializers.CharField(max_length=255, required=False)
    description = serializers.CharField(required=False)
    address     = serializers.CharField(required=False)
    phone       = serializers.CharField(required=False)
    min_price   = serializers.IntegerField(required=False)
    logo        = serializers.ImageField(required=False)
