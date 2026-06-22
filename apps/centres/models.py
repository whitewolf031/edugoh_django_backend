from django.db import models
from common.models import BaseModel
from apps.users.models import User
from common.file_upload import centre_logo_upload_path


class EducationCentre(BaseModel):
    class Status(models.TextChoices):
        PENDING  = "pending",  "Pending"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"

    title         = models.CharField(max_length=255)
    description   = models.TextField(blank=True)
    address       = models.CharField(max_length=500, blank=True)
    phone         = models.CharField(max_length=20, blank=True)
    website       = models.URLField(blank=True)
    logo          = models.ImageField(upload_to=centre_logo_upload_path, null=True, blank=True)
    latitude      = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    longitude     = models.DecimalField(max_digits=10, decimal_places=7, null=True, blank=True)
    avg_rating    = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    like_count    = models.PositiveIntegerField(default=0)
    comment_count = models.PositiveIntegerField(default=0)
    status        = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    min_price     = models.PositiveIntegerField(default=0)
    created_by    = models.ForeignKey(User, on_delete=models.CASCADE, related_name="centres")

    class Meta:
        db_table = "education_centres"
        verbose_name = "Ta'lim markazi"
        verbose_name_plural = "Ta'lim markazlari"

    def __str__(self):
        return self.title


class Like(BaseModel):
    user   = models.ForeignKey(User, on_delete=models.CASCADE, related_name="likes")
    centre = models.ForeignKey(EducationCentre, on_delete=models.CASCADE, related_name="likes")

    class Meta:
        db_table = "likes"
        unique_together = ("user", "centre")
