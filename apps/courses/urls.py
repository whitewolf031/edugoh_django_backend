from django.urls import path
from apps.courses.views import CourseViewSet

app_name = "courses"

urlpatterns = [
    path("",          CourseViewSet.as_view({"get": "list",     "post": "create"}),  name="list"),
    path("<int:pk>/", CourseViewSet.as_view({"get": "retrieve", "patch": "update",   "delete": "destroy"}), name="detail"),
]
