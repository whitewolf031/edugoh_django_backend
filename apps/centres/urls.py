from django.urls import path
from apps.centres.views import CentreViewSet

app_name = "centres"

urlpatterns = [
    path("",           CentreViewSet.as_view({"get": "list",     "post": "create"}),  name="list"),
    path("my/",        CentreViewSet.as_view({"get": "my"}),                          name="my"),
    path("<int:pk>/",  CentreViewSet.as_view({"get": "retrieve", "patch": "update",   "delete": "destroy"}), name="detail"),
    path("<int:pk>/like/", CentreViewSet.as_view({"post": "like"}),                   name="like"),
]
