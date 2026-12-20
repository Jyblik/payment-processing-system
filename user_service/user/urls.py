from django.urls import path

from .views import (Register, Login, Retrieve)

urlpatterns = [
    path("register/", Register.as_view(), name="register"),
    path("login/", Login.as_view(), name="login"),
    path("retrieve/<uuid:pk>/", Retrieve.as_view(), name="retrieve"),
]