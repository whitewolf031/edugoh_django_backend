from django.urls import path
from apps.categories.views import CategoryViewSet

app_name = "categories"

urlpatterns = [
    path("",        CategoryViewSet.as_view({"get": "list",     "post": "create"}),  name="list"),
    path("<int:pk>/", CategoryViewSet.as_view({"get": "retrieve", "patch": "update", "delete": "destroy"}), name="detail"),
]
