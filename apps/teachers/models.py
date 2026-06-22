from django.db import models
from common.models import BaseModel
from apps.centres.models import EducationCentre
from common.file_upload import teacher_avatar_upload_path


class Teacher(BaseModel):
    centre           = models.ForeignKey(EducationCentre, on_delete=models.CASCADE, related_name="teachers")
    fullname         = models.CharField(max_length=255)
    bio              = models.TextField(blank=True)
    avatar           = models.ImageField(upload_to=teacher_avatar_upload_path, null=True, blank=True)
    specialization   = models.CharField(max_length=255, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    achievements     = models.JSONField(default=list, blank=True)

    class Meta:
        db_table = "teachers"
        verbose_name = "O'qituvchi"
        verbose_name_plural = "O'qituvchilar"

    def __str__(self):
        return f"{self.fullname} ({self.centre.title})"
