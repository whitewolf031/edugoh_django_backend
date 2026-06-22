import pytest


@pytest.mark.django_db
def test_category_list(client):
    res = client.get("/api/v1/categories/")
    assert res.status_code == 200


@pytest.mark.django_db
def test_category_create_admin(admin_client):
    res = admin_client.post("/api/v1/categories/", {
        "name": "IT", "description": "IT kurslari"
    }, content_type="application/json")
    assert res.status_code == 201
    assert res.data["name"] == "IT"


@pytest.mark.django_db
def test_category_create_forbidden_student(student_client):
    res = student_client.post("/api/v1/categories/", {
        "name": "IT"
    }, content_type="application/json")
    assert res.status_code == 403


@pytest.mark.django_db
def test_category_delete_admin(admin_client, category):
    res = admin_client.delete(f"/api/v1/categories/{category.id}/")
    assert res.status_code == 204
