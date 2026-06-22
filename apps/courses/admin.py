from django.contrib import admin
from apps.courses.models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "centre", "status", "price", "created_at")
    list_filter  = ("status", "type", "level")
    search_fields = ("title",)
