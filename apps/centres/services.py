from apps.centres.models import EducationCentre, Like
from apps.centres.selectors import get_centre_by_id, is_liked
from common.exceptions import PermissionDenied
from common.file_upload import validate_image, compress_image


def create_centre(*, owner, title: str, description: str = "",
                  address: str = "", phone: str = "", logo=None, **kwargs) -> EducationCentre:
    centre = EducationCentre.objects.create(
        created_by=owner,
        title=title,
        description=description,
        address=address,
        phone=phone,
        **kwargs,
    )
    if logo:
        validate_image(logo)
        centre.logo = logo
        centre.save()
        compress_image(centre.logo, max_width=600)

    from apps.centre_requests.models import CentreRequest
    CentreRequest.objects.create(centre=centre)
    return centre


def update_centre(*, centre_id: int, user, logo=None, **kwargs) -> EducationCentre:
    centre = get_centre_by_id(centre_id)
    if centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    for field, value in kwargs.items():
        setattr(centre, field, value)
    if logo:
        validate_image(logo)
        centre.logo = logo
        centre.save()
        compress_image(centre.logo, max_width=600)
        return centre
    centre.save()
    return centre


def delete_centre(*, centre_id: int, user) -> None:
    centre = get_centre_by_id(centre_id)
    if centre.created_by != user and user.role != "admin":
        raise PermissionDenied()
    centre.delete()


def toggle_like(*, user, centre_id: int) -> dict:
    if is_liked(user, centre_id):
        Like.objects.filter(user=user, centre_id=centre_id).delete()
        EducationCentre.objects.filter(id=centre_id).update(
            like_count=EducationCentre.objects.get(id=centre_id).like_count - 1
        )
        return {"liked": False}
    else:
        Like.objects.create(user=user, centre_id=centre_id)
        EducationCentre.objects.filter(id=centre_id).update(
            like_count=EducationCentre.objects.get(id=centre_id).like_count + 1
        )
        return {"liked": True}
