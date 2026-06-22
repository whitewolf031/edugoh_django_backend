from apps.centres.models import EducationCentre, Like


def get_all_centres(status=None):
    qs = EducationCentre.objects.select_related("created_by").order_by("-created_at")
    if status:
        qs = qs.filter(status=status)
    return qs


def get_centre_by_id(centre_id: int) -> EducationCentre:
    return EducationCentre.objects.select_related("created_by").get(id=centre_id)


def get_centres_by_owner(user):
    return EducationCentre.objects.filter(created_by=user).order_by("-created_at")


def is_liked(user, centre_id: int) -> bool:
    return Like.objects.filter(user=user, centre_id=centre_id).exists()
