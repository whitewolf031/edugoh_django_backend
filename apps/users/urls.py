from django.urls import path
from apps.users.views import UserViewSet

app_name = "users"

urlpatterns = [
    path("", UserViewSet.as_view({"get": "list"}), name="list"),
    path("<int:pk>/", UserViewSet.as_view({"get": "retrieve"}), name="detail"),
    path("me/", UserViewSet.as_view({"get": "me", "patch": "me"}), name="me"),
    path("change-password/", UserViewSet.as_view({"post": "change_password"}), name="change-password"),
]
