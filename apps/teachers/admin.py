from django.contrib import admin
from apps.teachers.models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display  = ("id", "fullname", "centre", "specialization", "experience_years", "created_at")
    search_fields = ("fullname", "specialization")
    list_filter   = ("centre",)
