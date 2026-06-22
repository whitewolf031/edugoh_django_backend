import pytest
from apps.users.models import User


@pytest.mark.django_db
def test_user_str(student_user):
    assert student_user.phone in str(student_user)


@pytest.mark.django_db
def test_user_default_role():
    user = User.objects.create_user(phone="998901111111", password="pass", fullname="Test")
    assert user.role == "student"


@pytest.mark.django_db
def test_superuser_creation():
    user = User.objects.create_superuser(phone="998901111111", password="pass", fullname="Admin")
    assert user.is_staff is True
    assert user.is_superuser is True
    assert user.role == "admin"
