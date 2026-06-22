import pytest
from apps.courses.services import create_course, update_course, delete_course
from common.exceptions import PermissionDenied


@pytest.mark.django_db
def test_create_course_success(centre):
    course = create_course(centre=centre, title="Python", price=500000)
    assert course.title == "Python"
    assert course.centre == centre


@pytest.mark.django_db
def test_update_course_owner(owner_user, centre):
    course = create_course(centre=centre, title="Python", price=500000)
    updated = update_course(course_id=course.id, user=owner_user, title="Django")
    assert updated.title == "Django"


@pytest.mark.django_db
def test_update_course_permission_denied(student_user, centre):
    course = create_course(centre=centre, title="Python", price=500000)
    with pytest.raises(PermissionDenied):
        update_course(course_id=course.id, user=student_user, title="Django")


@pytest.mark.django_db
def test_delete_course(owner_user, centre):
    from apps.courses.models import Course
    course = create_course(centre=centre, title="Python", price=500000)
    delete_course(course_id=course.id, user=owner_user)
    assert Course.objects.filter(id=course.id).count() == 0
