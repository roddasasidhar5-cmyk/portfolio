from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views
from .forms import StaffLoginForm

urlpatterns = [
    path("", views.home, name="home"),
    path("contact/", views.contact, name="contact"),
    path("login/", LoginView.as_view(template_name="portfolio/login.html", authentication_form=StaffLoginForm,
                                     redirect_authenticated_user=True), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("api/save/", views.api_save, name="api_save"),
    path("api/add/", views.api_add, name="api_add"),
    path("api/delete/", views.api_delete, name="api_delete"),
]
