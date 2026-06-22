from apps.courses.models import Course
from apps.courses.selectors import get_course_by_id
from common.exceptions import PermissionDenied


def create_course(*, centre, **kwargs) -> Course:
    return Course.objects.create(centre=centre, **kwargs)


def update_course(*, course_id: int, user, **kwargs) -> Course:
    course = get_course_by_id(course_id)
    if course.centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    for field, value in kwargs.items():
        setattr(course, field, value)
    course.save()
    return course


def delete_course(*, course_id: int, user) -> None:
    course = get_course_by_id(course_id)
    if course.centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    course.delete()
