from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from common.models import BaseModel
from common.file_upload import avatar_upload_path


class UserManager(BaseUserManager):
    def create_user(self, phone, password=None, **extra_fields):
        if not phone:
            raise ValueError("Phone majburiy")
        user = self.model(phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", "admin")
        return self.create_user(phone, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin, BaseModel):
    class Role(models.TextChoices):
        ADMIN   = "admin",   "Admin"
        OWNER   = "owner",   "Owner"
        STUDENT = "student", "Student"

    fullname  = models.CharField(max_length=255)
    phone     = models.CharField(max_length=20, unique=True)
    role      = models.CharField(max_length=20, choices=Role.choices, default=Role.STUDENT)
    avatar    = models.ImageField(upload_to=avatar_upload_path, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff  = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD  = "phone"
    REQUIRED_FIELDS = ["fullname"]

    class Meta:
        db_table = "users"
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"

    def __str__(self):
        return f"{self.fullname} ({self.phone})"
