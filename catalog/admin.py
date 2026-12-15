from django.contrib import admin

from .models import (
    Brand,
    Category,
    PriceAlert,
    PriceHistory,
    Product,
    ProductImage,
    ProductSpecification,
    Review,
    Wishlist,
)


class ProductSpecificationInline(admin.TabularInline):
    model = ProductSpecification
    extra = 1


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "effective_catalog_price", "stock", "is_featured", "is_active")
    list_filter = ("is_active", "is_featured", "category", "brand")
    search_fields = ("name", "description", "brand__name", "category__name")
    prepopulated_fields = {"slug": ("name",)}
    list_select_related = ("brand", "category")
    inlines = [ProductSpecificationInline, ProductImageInline]
    readonly_fields = ("average_rating", "total_reviews", "created_at", "updated_at")

    @admin.display(description="Current price")
    def effective_catalog_price(self, obj: Product):
        return f"₹{obj.effective_price}"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "description")


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "website")
    search_fields = ("name",)


@admin.register(PriceHistory)
class PriceHistoryAdmin(admin.ModelAdmin):
    list_display = ("product", "old_price", "new_price", "changed_at")
    list_select_related = ("product",)
    list_filter = ("changed_at",)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "rating", "created_at")
    list_select_related = ("product", "user")
    list_filter = ("rating", "created_at")
    search_fields = ("product__name", "user__username", "comment")


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ("user", "product", "added_at")
    list_select_related = ("user", "product")


@admin.register(PriceAlert)
class PriceAlertAdmin(admin.ModelAdmin):
    list_display = ("user", "product", "target_price", "is_active", "notified_at")
    list_select_related = ("user", "product")
    list_filter = ("is_active", "notified_at")


admin.site.site_header = "ElectroHub administration"
admin.site.site_title = "ElectroHub admin"
admin.site.index_title = "Catalog data management"
