from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    fullname = serializers.CharField(max_length=255)
    phone    = serializers.CharField(max_length=20)
    password = serializers.CharField(min_length=6)
    role     = serializers.ChoiceField(choices=["student", "owner"], default="student")


class LoginSerializer(serializers.Serializer):
    phone    = serializers.CharField(max_length=20)
    password = serializers.CharField()


class RefreshSerializer(serializers.Serializer):
    refresh = serializers.CharField()


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()


class UserSerializer(serializers.Serializer):
    id       = serializers.IntegerField()
    fullname = serializers.CharField()
    phone    = serializers.CharField()
    role     = serializers.CharField()


class AuthResponseSerializer(serializers.Serializer):
    user    = UserSerializer()
    access  = serializers.CharField()
    refresh = serializers.CharField()


class RefreshResponseSerializer(serializers.Serializer):
    access = serializers.CharField()
