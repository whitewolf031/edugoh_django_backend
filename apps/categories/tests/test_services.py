import pytest
from apps.categories.services import create_category, update_category, delete_category
from common.exceptions import AlreadyExists


@pytest.mark.django_db
def test_create_category_success():
    cat = create_category(name="IT", description="IT kurslari")
    assert cat.name == "IT"


@pytest.mark.django_db
def test_create_category_duplicate():
    create_category(name="IT")
    with pytest.raises(AlreadyExists):
        create_category(name="IT")


@pytest.mark.django_db
def test_update_category(category):
    updated = update_category(category_id=category.id, name="Fizika")
    assert updated.name == "Fizika"


@pytest.mark.django_db
def test_delete_category(category):
    from apps.categories.models import Category
    delete_category(category_id=category.id)
    assert Category.objects.filter(id=category.id).count() == 0
