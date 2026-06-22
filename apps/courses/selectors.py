from apps.courses.models import Course


def get_all_courses(centre_id=None, status="active"):
    qs = Course.objects.select_related("centre", "category", "teacher").order_by("-created_at")
    if centre_id:
        qs = qs.filter(centre_id=centre_id)
    if status:
        qs = qs.filter(status=status)
    return qs


def get_course_by_id(course_id: int) -> Course:
    return Course.objects.select_related("centre", "category", "teacher").get(id=course_id)
