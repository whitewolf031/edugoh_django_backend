from rest_framework.exceptions import APIException
from rest_framework import status


class ValidationError(APIException):
    status_code = status.HTTP_400_BAD_REQUEST
    default_detail = "Validation xatosi."


class NotFound(APIException):
    status_code = status.HTTP_404_NOT_FOUND
    default_detail = "Topilmadi."


class PermissionDenied(APIException):
    status_code = status.HTTP_403_FORBIDDEN
    default_detail = "Ruxsat yo'q."


class AlreadyExists(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Allaqachon mavjud."
