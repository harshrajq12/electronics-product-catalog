from django.urls import path

from . import views


app_name = "catalog"

urlpatterns = [
    path("", views.home, name="home"),
    path("health/", views.healthcheck, name="healthcheck"),
    path("products/", views.product_list, name="product_list"),
    path("categories/<slug:category_slug>/", views.product_list, name="category_detail"),
    path("brands/<int:brand_id>/", views.product_list, name="brand_detail"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"),
    path("products/<slug:slug>/review/", views.submit_review, name="submit_review"),
    path("products/<int:product_id>/compare/", views.compare_toggle, name="compare_toggle"),
    path("compare/", views.compare, name="compare"),
    path("compare/clear/", views.clear_comparison, name="clear_comparison"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path("wishlist/<int:product_id>/toggle/", views.toggle_wishlist, name="toggle_wishlist"),
    path("alerts/", views.alerts, name="alerts"),
    path("alerts/<int:product_id>/save/", views.save_price_alert, name="save_price_alert"),
    path("alerts/<int:alert_id>/cancel/", views.cancel_price_alert, name="cancel_price_alert"),
    path("accounts/register/", views.register, name="register"),
    path("accounts/register/submit/", views.register_submit, name="register_submit"),
]
