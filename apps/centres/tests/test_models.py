import pytest
from apps.centres.models import EducationCentre


@pytest.mark.django_db
def test_centre_str(centre):
    assert "EduTop" in str(centre)


@pytest.mark.django_db
def test_centre_default_status(owner_user):
    centre = EducationCentre.objects.create(title="Test", created_by=owner_user)
    assert centre.status == "pending"
