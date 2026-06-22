from django.db import models
from common.models import BaseModel
from apps.centres.models import EducationCentre
from apps.categories.models import Category
from apps.users.models import User


class Course(BaseModel):
    class Type(models.TextChoices):
        ONLINE  = "online",  "Online"
        OFFLINE = "offline", "Offline"

    class Level(models.TextChoices):
        BEGINNER     = "beginner",     "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED     = "advanced",     "Advanced"

    class Status(models.TextChoices):
        ACTIVE   = "active",   "Active"
        INACTIVE = "inactive", "Inactive"
        DRAFT    = "draft",    "Draft"

    centre      = models.ForeignKey(EducationCentre, on_delete=models.CASCADE, related_name="courses")
    category    = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    teacher     = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="teaching_courses")
    title       = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price       = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    duration    = models.PositiveIntegerField(default=0, help_text="Kunlarda")
    type        = models.CharField(max_length=20, choices=Type.choices, default=Type.OFFLINE)
    level       = models.CharField(max_length=20, choices=Level.choices, default=Level.BEGINNER)
    status      = models.CharField(max_length=20, choices=Status.choices, default=Status.DRAFT)
    max_students = models.PositiveIntegerField(default=0)
    certificate = models.BooleanField(default=False)

    class Meta:
        db_table = "courses"
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"

    def __str__(self):
        return self.title
