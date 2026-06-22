from django.contrib import admin
from apps.centres.models import EducationCentre, Like


@admin.register(EducationCentre)
class CentreAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status", "created_by", "created_at")
    list_filter  = ("status",)
    search_fields = ("title", "address")


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "centre", "created_at")
