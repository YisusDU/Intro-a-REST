from django.urls import path
from .views import (
    ProductAPIView, 
    ProductAPIModify
    )

urlpatterns = [
    path("", ProductAPIView.as_view(), name="product-api"),
    path("<int:pk>/", ProductAPIModify.as_view(), name="product-api-modify"),
]