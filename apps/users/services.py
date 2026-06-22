from apps.users.models import User
from apps.users.selectors import user_exists_by_phone
from common.exceptions import AlreadyExists, NotFound
from common.file_upload import validate_image, compress_image


def create_user(*, fullname: str, phone: str, password: str, role: str = "student") -> User:
    if user_exists_by_phone(phone):
        raise AlreadyExists("Bu telefon raqam allaqachon ro'xatdan o'tgan.")
    user = User.objects.create_user(phone=phone, password=password, fullname=fullname, role=role)
    return user


def update_user(*, user: User, fullname: str = None, avatar=None) -> User:
    if fullname:
        user.fullname = fullname
    if avatar:
        validate_image(avatar)
        user.avatar = avatar
        user.save()
        compress_image(user.avatar, max_width=400)
        return user
    user.save()
    return user


def change_password(*, user: User, old_password: str, new_password: str) -> None:
    if not user.check_password(old_password):
        from common.exceptions import ValidationError
        raise ValidationError("Eski parol noto'g'ri.")
    user.set_password(new_password)
    user.save()
