from apps.teachers.models import Teacher
from apps.teachers.selectors import get_teacher_by_id
from common.exceptions import PermissionDenied
from common.file_upload import validate_image, compress_image


def create_teacher(*, centre, fullname: str, bio: str = "",
                   specialization: str = "", experience_years: int = 0,
                   achievements: list = None, avatar=None) -> Teacher:
    teacher = Teacher.objects.create(
        centre=centre,
        fullname=fullname,
        bio=bio,
        specialization=specialization,
        experience_years=experience_years,
        achievements=achievements or [],
    )
    if avatar:
        validate_image(avatar)
        teacher.avatar = avatar
        teacher.save()
        compress_image(teacher.avatar, max_width=400)
    return teacher


def update_teacher(*, teacher_id: int, user, avatar=None, **kwargs) -> Teacher:
    teacher = get_teacher_by_id(teacher_id)
    if teacher.centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    for field, value in kwargs.items():
        setattr(teacher, field, value)
    if avatar:
        validate_image(avatar)
        teacher.avatar = avatar
        teacher.save()
        compress_image(teacher.avatar, max_width=400)
        return teacher
    teacher.save()
    return teacher


def delete_teacher(*, teacher_id: int, user) -> None:
    teacher = get_teacher_by_id(teacher_id)
    if teacher.centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    teacher.delete()
