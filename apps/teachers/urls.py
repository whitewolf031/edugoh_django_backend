from django.urls import path
from apps.teachers.views import TeacherViewSet

app_name = "teachers"

urlpatterns = [
    path("",          TeacherViewSet.as_view({"get": "list",     "post": "create"}),  name="list"),
    path("<int:pk>/", TeacherViewSet.as_view({"get": "retrieve", "patch": "update",   "delete": "destroy"}), name="detail"),
]
