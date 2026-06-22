from rest_framework import serializers
from apps.courses.models import Course


class CourseListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ("id", "title", "price", "duration", "type", "level", "status", "certificate", "created_at")


class CourseDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = "__all__"


class CourseCreateSerializer(serializers.Serializer):
    centre_id   = serializers.IntegerField()
    category_id = serializers.IntegerField(required=False)
    title       = serializers.CharField(max_length=255)
    description = serializers.CharField(required=False, default="")
    price       = serializers.DecimalField(max_digits=12, decimal_places=2, default=0)
    duration    = serializers.IntegerField(default=0)
    type        = serializers.ChoiceField(choices=["online", "offline"], default="offline")
    level       = serializers.ChoiceField(choices=["beginner", "intermediate", "advanced"], default="beginner")
    max_students = serializers.IntegerField(default=0)
    certificate  = serializers.BooleanField(default=False)
