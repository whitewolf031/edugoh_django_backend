import os
from PIL import Image
from django.core.exceptions import ValidationError


ALLOWED_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/webp']
MAX_FILE_SIZE_MB = 5
MAX_FILE_SIZE = MAX_FILE_SIZE_MB * 1024 * 1024


def validate_image(file):
    if file.size > MAX_FILE_SIZE:
        raise ValidationError(f"Fayl hajmi {MAX_FILE_SIZE_MB}MB dan oshmasligi kerak.")
    content_type = getattr(file, 'content_type', None)
    if content_type and content_type not in ALLOWED_IMAGE_TYPES:
        raise ValidationError("Faqat JPEG, PNG yoki WEBP formatida rasm yuklanishi mumkin.")


def compress_image(image_field, max_width=800, quality=85):
    if not image_field:
        return
    img = Image.open(image_field)
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
    if img.width > max_width:
        ratio = max_width / img.width
        new_height = int(img.height * ratio)
        img = img.resize((max_width, new_height), Image.LANCZOS)
    img.save(image_field.path, optimize=True, quality=quality)


def avatar_upload_path(instance, filename):
    ext = filename.split('.')[-1].lower()
    return f"avatars/user_{instance.id}.{ext}"


def centre_logo_upload_path(instance, filename):
    ext = filename.split('.')[-1].lower()
    return f"logos/centre_{instance.id}.{ext}"


def teacher_avatar_upload_path(instance, filename):
    ext = filename.split('.')[-1].lower()
    return f"avatars/teachers/teacher_{instance.id}.{ext}"