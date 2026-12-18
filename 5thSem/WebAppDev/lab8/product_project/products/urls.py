from django.urls import path
from . import views

urlpatterns = [
    path("product/<int:product_id>/", views.product_page, name="product_page"),
]