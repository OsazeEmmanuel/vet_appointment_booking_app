from django.urls import path
from . import views
from django.contrib.auth import views as auth_view

urlpatterns = [
    path("appointment/", views.appointment, name="appointment"),
    path("register/", views.register, name="register"),
    path("login/", auth_view.LoginView.as_view(template_name="users/login.html"), name="login"),
    path("logout/", views.custom_logout, name="logout"),
    path("my-appointments/", views.my_appointments, name="my_appointments")
]