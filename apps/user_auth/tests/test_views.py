import pytest


@pytest.mark.django_db
def test_register_view(client):
    res = client.post("/api/v1/user-auth/register/", {
        "fullname": "Ali Vali",
        "phone": "998901111111",
        "password": "pass123",
        "role": "student",
    }, content_type="application/json")
    assert res.status_code == 201
    assert "access" in res.data
    assert "user" in res.data


@pytest.mark.django_db
def test_login_view(client):
    client.post("/api/v1/user-auth/register/", {
        "fullname": "Ali", "phone": "998901111111", "password": "pass123",
    }, content_type="application/json")

    res = client.post("/api/v1/user-auth/login/", {
        "phone": "998901111111", "password": "pass123",
    }, content_type="application/json")
    assert res.status_code == 200
    assert "access" in res.data


@pytest.mark.django_db
def test_login_wrong_credentials(client):
    res = client.post("/api/v1/user-auth/login/", {
        "phone": "998901111111", "password": "wrong",
    }, content_type="application/json")
    assert res.status_code == 400


@pytest.mark.django_db
def test_refresh_view(client):
    reg = client.post("/api/v1/user-auth/register/", {
        "fullname": "Ali", "phone": "998901111111", "password": "pass123",
    }, content_type="application/json")

    res = client.post("/api/v1/user-auth/refresh/", {
        "refresh": reg.data["refresh"],
    }, content_type="application/json")
    assert res.status_code == 200
    assert "access" in res.data


@pytest.mark.django_db
def test_logout_view(client):
    reg = client.post("/api/v1/user-auth/register/", {
        "fullname": "Ali", "phone": "998901111111", "password": "pass123",
    }, content_type="application/json")

    client.defaults["HTTP_AUTHORIZATION"] = f"Bearer {reg.data['access']}"
    res = client.post("/api/v1/user-auth/logout/", {
        "refresh": reg.data["refresh"],
    }, content_type="application/json")
    assert res.status_code == 205
