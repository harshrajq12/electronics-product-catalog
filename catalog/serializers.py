from rest_framework import serializers

from .models import Brand, Category, Product, ProductSpecification


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "icon"]


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ["id", "name", "website"]


class ProductSpecificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSpecification
        fields = ["key", "value"]


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    brand = BrandSerializer(read_only=True)
    specifications = ProductSpecificationSerializer(many=True, read_only=True)
    effective_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    discount_percent = serializers.IntegerField(read_only=True)
    detail_url = serializers.HyperlinkedIdentityField(view_name="catalog:product_detail", lookup_field="slug")

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "detail_url",
            "category",
            "brand",
            "description",
            "price",
            "discount_price",
            "effective_price",
            "discount_percent",
            "stock",
            "average_rating",
            "total_reviews",
            "specifications",
        ]
