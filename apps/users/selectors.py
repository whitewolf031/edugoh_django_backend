from apps.users.models import User


def get_user_by_id(user_id: int) -> User:
    return User.objects.get(id=user_id)


def get_user_by_phone(phone: str) -> User:
    return User.objects.get(phone=phone)


def get_all_users():
    return User.objects.all().order_by("-created_at")


def user_exists_by_phone(phone: str) -> bool:
    return User.objects.filter(phone=phone).exists()
