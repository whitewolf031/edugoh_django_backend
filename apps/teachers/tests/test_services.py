import pytest
from apps.teachers.services import create_teacher, update_teacher, delete_teacher
from common.exceptions import PermissionDenied


@pytest.mark.django_db
def test_create_teacher_success(centre):
    teacher = create_teacher(
        centre=centre, fullname="Sardor Usmonov",
        specialization="Python", experience_years=5,
    )
    assert teacher.fullname == "Sardor Usmonov"
    assert teacher.centre == centre


@pytest.mark.django_db
def test_update_teacher_owner(owner_user, centre):
    teacher = create_teacher(centre=centre, fullname="Sardor", specialization="Python")
    updated = update_teacher(teacher_id=teacher.id, user=owner_user, fullname="Bobur")
    assert updated.fullname == "Bobur"


@pytest.mark.django_db
def test_update_teacher_permission_denied(student_user, centre):
    teacher = create_teacher(centre=centre, fullname="Sardor", specialization="Python")
    with pytest.raises(PermissionDenied):
        update_teacher(teacher_id=teacher.id, user=student_user, fullname="Bobur")


@pytest.mark.django_db
def test_delete_teacher(owner_user, centre):
    from apps.teachers.models import Teacher
    teacher = create_teacher(centre=centre, fullname="Sardor", specialization="Python")
    delete_teacher(teacher_id=teacher.id, user=owner_user)
    assert Teacher.objects.filter(id=teacher.id).count() == 0
