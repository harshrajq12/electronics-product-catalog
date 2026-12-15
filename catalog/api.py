from rest_framework import viewsets
from django.db.models import Q

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """Public read-only product API backed by Django REST Framework."""

    serializer_class = ProductSerializer
    lookup_field = "pk"

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).select_related("category", "brand").prefetch_related(
            "specifications"
        )
        query = self.request.query_params.get("q", "").strip()
        if query:
            queryset = queryset.filter(Q(name__icontains=query) | Q(brand__name__icontains=query)).distinct()
        return queryset
