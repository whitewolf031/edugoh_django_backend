import pytest
from apps.centres.services import create_centre, update_centre, delete_centre, toggle_like
from common.exceptions import PermissionDenied


@pytest.mark.django_db
def test_create_centre_success(owner_user):
    centre = create_centre(owner=owner_user, title="EduTop", address="Toshkent")
    assert centre.title == "EduTop"
    assert centre.created_by == owner_user
    assert centre.status == "pending"


@pytest.mark.django_db
def test_create_centre_creates_request(owner_user):
    from apps.centre_requests.models import CentreRequest
    centre = create_centre(owner=owner_user, title="EduTop")
    assert CentreRequest.objects.filter(centre=centre).exists()


@pytest.mark.django_db
def test_update_centre_owner(owner_user, centre):
    updated = update_centre(centre_id=centre.id, user=owner_user, title="Yangi Nom")
    assert updated.title == "Yangi Nom"


@pytest.mark.django_db
def test_update_centre_permission_denied(student_user, centre):
    with pytest.raises(PermissionDenied):
        update_centre(centre_id=centre.id, user=student_user, title="Yangi Nom")


@pytest.mark.django_db
def test_delete_centre_owner(owner_user, centre):
    from apps.centres.models import EducationCentre
    delete_centre(centre_id=centre.id, user=owner_user)
    assert EducationCentre.objects.filter(id=centre.id).count() == 0


@pytest.mark.django_db
def test_delete_centre_permission_denied(student_user, centre):
    with pytest.raises(PermissionDenied):
        delete_centre(centre_id=centre.id, user=student_user)


@pytest.mark.django_db
def test_toggle_like(student_user, centre):
    result = toggle_like(user=student_user, centre_id=centre.id)
    assert result["liked"] is True
    result2 = toggle_like(user=student_user, centre_id=centre.id)
    assert result2["liked"] is False
