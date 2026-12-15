from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api import ProductViewSet


router = DefaultRouter()
router.register("products", ProductViewSet, basename="product-api")

urlpatterns = [path("", include(router.urls))]
