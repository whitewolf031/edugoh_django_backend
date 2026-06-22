import pytest


@pytest.mark.django_db
def test_teachers_list(client):
    res = client.get("/api/v1/teachers/")
    assert res.status_code == 200


@pytest.mark.django_db
def test_teacher_create(owner_client, centre):
    res = owner_client.post("/api/v1/teachers/", {
        "centre_id": centre.id,
        "fullname": "Sardor Usmonov",
        "specialization": "Python",
        "experience_years": 5,
    }, content_type="application/json")
    assert res.status_code == 201
    assert res.data["fullname"] == "Sardor Usmonov"


@pytest.mark.django_db
def test_teacher_create_unauthenticated(client, centre):
    res = client.post("/api/v1/teachers/", {
        "centre_id": centre.id,
        "fullname": "Sardor",
    }, content_type="application/json")
    assert res.status_code == 401


@pytest.mark.django_db
def test_teacher_list_by_centre(client, centre):
    res = client.get(f"/api/v1/teachers/?centre_id={centre.id}")
    assert res.status_code == 200
