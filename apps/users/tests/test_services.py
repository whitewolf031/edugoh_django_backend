import pytest
from apps.users.services import create_user, update_user, change_password
from common.exceptions import AlreadyExists, ValidationError


@pytest.mark.django_db
def test_create_user_success():
    user = create_user(fullname="Ali", phone="998901111111", password="pass123")
    assert user.phone == "998901111111"
    assert user.role == "student"


@pytest.mark.django_db
def test_create_user_duplicate():
    create_user(fullname="Ali", phone="998901111111", password="pass123")
    with pytest.raises(AlreadyExists):
        create_user(fullname="Vali", phone="998901111111", password="pass456")


@pytest.mark.django_db
def test_create_user_owner_role():
    user = create_user(fullname="Owner", phone="998901111111", password="pass123", role="owner")
    assert user.role == "owner"


@pytest.mark.django_db
def test_update_user_fullname(student_user):
    user = update_user(user=student_user, fullname="Yangi Ism")
    assert user.fullname == "Yangi Ism"


@pytest.mark.django_db
def test_change_password_success(student_user):
    change_password(user=student_user, old_password="student123", new_password="newpass456")
    student_user.refresh_from_db()
    assert student_user.check_password("newpass456")


@pytest.mark.django_db
def test_change_password_wrong_old(student_user):
    from common.exceptions import ValidationError
    with pytest.raises(ValidationError):
        change_password(user=student_user, old_password="wrongpass", new_password="newpass456")
