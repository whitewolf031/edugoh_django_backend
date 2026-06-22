import pytest


@pytest.mark.django_db
def test_me_get(student_client, student_user):
    res = student_client.get("/api/v1/users/me/")
    assert res.status_code == 200
    assert res.data["phone"] == student_user.phone


@pytest.mark.django_db
def test_me_patch(student_client):
    res = student_client.patch("/api/v1/users/me/", {
        "fullname": "Yangi Ism",
    }, content_type="application/json")
    assert res.status_code == 200
    assert res.data["fullname"] == "Yangi Ism"


@pytest.mark.django_db
def test_users_list_admin(admin_client):
    res = admin_client.get("/api/v1/users/")
    assert res.status_code == 200


@pytest.mark.django_db
def test_users_list_forbidden_for_student(student_client):
    res = student_client.get("/api/v1/users/")
    assert res.status_code == 403


@pytest.mark.django_db
def test_change_password(student_client):
    res = student_client.post("/api/v1/users/change-password/", {
        "old_password": "student123",
        "new_password": "newpass456",
    }, content_type="application/json")
    assert res.status_code == 200
