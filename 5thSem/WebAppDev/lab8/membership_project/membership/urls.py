from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path(
        "register/submit/<str:name>/<str:email>/<int:age>/<str:password>/",
        views.registration_confirmation,
        name="registration_confirmation",
    ),
]