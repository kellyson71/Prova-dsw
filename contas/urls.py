from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from .views import SignUpView

app_name = "contas"

urlpatterns = [
    path("login/", LoginView.as_view(template_name="contas/login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("cadastro/", SignUpView.as_view(), name="cadastro"),
]
