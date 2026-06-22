import pytest


@pytest.mark.django_db
def test_courses_list(client, centre):
    res = client.get(f"/api/v1/courses/?centre_id={centre.id}")
    assert res.status_code == 200


@pytest.mark.django_db
def test_course_create(owner_client, centre):
    res = owner_client.post("/api/v1/courses/", {
        "centre_id": centre.id,
        "title": "Python kursi",
        "price": "500000.00",
        "type": "offline",
        "level": "beginner",
    }, content_type="application/json")
    assert res.status_code == 201
    assert res.data["title"] == "Python kursi"


@pytest.mark.django_db
def test_course_create_unauthenticated(client, centre):
    res = client.post("/api/v1/courses/", {
        "centre_id": centre.id,
        "title": "Python",
    }, content_type="application/json")
    assert res.status_code == 401
