from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from apps.users.models import User
from apps.users.services import create_user
from common.exceptions import ValidationError


def register_user(*, fullname: str, phone: str, password: str, role: str = "student") -> tuple:
    user = create_user(fullname=fullname, phone=phone, password=password, role=role)
    tokens = _get_tokens(user)
    return user, tokens


def login_user(*, phone: str, password: str) -> tuple:
    user = authenticate(username=phone, password=password)
    if not user:
        raise ValidationError("Telefon raqam yoki parol noto'g'ri.")
    if not user.is_active:
        raise ValidationError("Hisob faol emas.")
    tokens = _get_tokens(user)
    return user, tokens


def logout_user(*, refresh_token: str) -> None:
    try:
        token = RefreshToken(refresh_token)
        token.blacklist()
    except Exception:
        raise ValidationError("Token noto'g'ri yoki eskirgan.")


def refresh_access_token(*, refresh: str) -> dict:
    try:
        token = RefreshToken(refresh)
        return {"access": str(token.access_token)}
    except Exception:
        raise ValidationError("Token noto'g'ri yoki eskirgan.")


def _get_tokens(user: User) -> dict:
    refresh = RefreshToken.for_user(user)
    return {
        "access":  str(refresh.access_token),
        "refresh": str(refresh),
    }
