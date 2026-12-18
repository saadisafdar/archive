from django.urls import path
from . import views

urlpatterns = [
    path("feedback/", views.feedback_form, name="feedback_form"),
    path(
        "feedback/submit/<str:name>/<str:email>/<int:rating>/<str:comments>/",
        views.feedback_submission,
        name="feedback_submission",
    ),
]