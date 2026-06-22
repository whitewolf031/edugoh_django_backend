from apps.categories.models import Category
from apps.categories.selectors import get_category_by_id
from common.exceptions import AlreadyExists


def create_category(*, name: str, description: str = "") -> Category:
    if Category.objects.filter(name=name).exists():
        raise AlreadyExists("Bu kategoriya allaqachon mavjud.")
    return Category.objects.create(name=name, description=description)


def update_category(*, category_id: int, name: str = None, description: str = None) -> Category:
    category = get_category_by_id(category_id)
    if name:
        category.name = name
    if description is not None:
        category.description = description
    category.save()
    return category


def delete_category(*, category_id: int) -> None:
    category = get_category_by_id(category_id)
    category.delete()
