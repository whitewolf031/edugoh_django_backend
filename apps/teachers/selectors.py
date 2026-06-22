from apps.teachers.models import Teacher


def get_teachers_by_centre(centre_id: int):
    return Teacher.objects.filter(centre_id=centre_id).order_by("-created_at")


def get_teacher_by_id(teacher_id: int) -> Teacher:
    return Teacher.objects.select_related("centre").get(id=teacher_id)


def get_all_teachers():
    return Teacher.objects.select_related("centre").order_by("-created_at")
