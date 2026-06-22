from rest_framework import serializers
from apps.teachers.models import Teacher


class TeacherListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ("id", "fullname", "specialization", "experience_years", "avatar", "created_at")


class TeacherDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = "__all__"


class TeacherCreateSerializer(serializers.Serializer):
    centre_id        = serializers.IntegerField()
    fullname         = serializers.CharField(max_length=255)
    bio              = serializers.CharField(required=False, default="")
    specialization   = serializers.CharField(required=False, default="")
    experience_years = serializers.IntegerField(required=False, default=0)
    achievements     = serializers.ListField(child=serializers.CharField(), required=False, default=list)
    avatar           = serializers.ImageField(required=False)


class TeacherUpdateSerializer(serializers.Serializer):
    fullname         = serializers.CharField(max_length=255, required=False)
    bio              = serializers.CharField(required=False)
    specialization   = serializers.CharField(required=False)
    experience_years = serializers.IntegerField(required=False)
    achievements     = serializers.ListField(child=serializers.CharField(), required=False)
    avatar           = serializers.ImageField(required=False)
