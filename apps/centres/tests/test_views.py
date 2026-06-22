import pytest


@pytest.mark.django_db
def test_centres_list(client):
    res = client.get("/api/v1/centres/")
    assert res.status_code == 200


@pytest.mark.django_db
def test_centre_create(owner_client):
    res = owner_client.post("/api/v1/centres/", {
        "title": "EduTop", "address": "Toshkent", "phone": "998901234567",
    }, content_type="application/json")
    assert res.status_code == 201
    assert res.data["title"] == "EduTop"


@pytest.mark.django_db
def test_centre_create_unauthenticated(client):
    res = client.post("/api/v1/centres/", {
        "title": "EduTop",
    }, content_type="application/json")
    assert res.status_code == 401


@pytest.mark.django_db
def test_centre_like(student_client, centre):
    res = student_client.post(f"/api/v1/centres/{centre.id}/like/")
    assert res.status_code == 200
    assert res.data["liked"] is True


@pytest.mark.django_db
def test_my_centres(owner_client, centre):
    res = owner_client.get("/api/v1/centres/my/")
    assert res.status_code == 200
    assert len(res.data) >= 1
