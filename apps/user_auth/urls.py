from django.urls import path
from apps.user_auth.views import LoginView, LogoutView, RefreshView, RegisterView

app_name = "user_auth"

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("login/",    LoginView.as_view(),    name="login"),
    path("logout/",   LogoutView.as_view(),   name="logout"),
    path("refresh/",  RefreshView.as_view(),  name="refresh"),
]
