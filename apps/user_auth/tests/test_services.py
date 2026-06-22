import pytest
from apps.user_auth.services import register_user, login_user, logout_user, refresh_access_token
from common.exceptions import ValidationError


@pytest.mark.django_db
def test_register_success():
    user, tokens = register_user(fullname="Ali", phone="998901111111", password="pass123")
    assert user.phone == "998901111111"
    assert user.fullname == "Ali"
    assert "access" in tokens
    assert "refresh" in tokens


@pytest.mark.django_db
def test_register_duplicate_phone():
    register_user(fullname="Ali", phone="998901111111", password="pass123")
    with pytest.raises(Exception):
        register_user(fullname="Vali", phone="998901111111", password="pass456")


@pytest.mark.django_db
def test_login_success():
    register_user(fullname="Ali", phone="998901111111", password="pass123")
    user, tokens = login_user(phone="998901111111", password="pass123")
    assert user.phone == "998901111111"
    assert "access" in tokens


@pytest.mark.django_db
def test_login_wrong_password():
    register_user(fullname="Ali", phone="998901111111", password="pass123")
    with pytest.raises(ValidationError):
        login_user(phone="998901111111", password="wrongpass")


@pytest.mark.django_db
def test_login_wrong_phone():
    with pytest.raises(ValidationError):
        login_user(phone="998909999999", password="pass123")


@pytest.mark.django_db
def test_logout_success():
    _, tokens = register_user(fullname="Ali", phone="998901111111", password="pass123")
    logout_user(refresh_token=tokens["refresh"])


@pytest.mark.django_db
def test_logout_invalid_token():
    with pytest.raises(ValidationError):
        logout_user(refresh_token="invalid_token")


@pytest.mark.django_db
def test_refresh_token():
    _, tokens = register_user(fullname="Ali", phone="998901111111", password="pass123")
    result = refresh_access_token(refresh=tokens["refresh"])
    assert "access" in result
