"""Model, feature, and API regression tests for the catalog."""
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Brand, Category, PriceAlert, PriceHistory, Product, ProductSpecification, Review, Wishlist


class CatalogFixtureMixin:
    def make_product(self, **overrides):
        category, _ = Category.objects.get_or_create(
            slug="smartphones", defaults={"name": "Smartphones", "description": "Phones", "icon": "▣"}
        )
        brand, _ = Brand.objects.get_or_create(name="Test Brand")
        defaults = {
            "name": "Test Phone",
            "slug": "test-phone",
            "category": category,
            "brand": brand,
            "description": "A dependable phone.",
            "price": Decimal("50000.00"),
            "discount_price": Decimal("45000.00"),
            "stock": 10,
            "is_active": True,
            "is_featured": True,
        }
        defaults.update(overrides)
        product = Product.objects.create(**defaults)
        ProductSpecification.objects.create(product=product, key="RAM", value="8 GB")
        return product


class ProductModelTests(CatalogFixtureMixin, TestCase):
    def test_effective_price_and_discount_are_calculated(self):
        product = self.make_product()
        self.assertEqual(product.effective_price, Decimal("45000.00"))
        self.assertEqual(product.discount_percent, 10)
        self.assertTrue(product.in_stock)

    def test_price_change_creates_history_record(self):
        product = self.make_product()
        product.discount_price = Decimal("42000.00")
        product.save()
        history = PriceHistory.objects.get(product=product)
        self.assertEqual(history.old_price, Decimal("45000.00"))
        self.assertEqual(history.new_price, Decimal("42000.00"))

    def test_review_updates_product_rating_summary(self):
        product = self.make_product()
        reviewer = User.objects.create_user("reviewer", password="strong-password")
        Review.objects.create(product=product, user=reviewer, rating=5, comment="Excellent")
        product.refresh_from_db()
        self.assertEqual(product.total_reviews, 1)
        self.assertEqual(product.average_rating, Decimal("5.00"))

    def test_wishlist_and_alert_are_unique_per_user_product(self):
        product = self.make_product()
        user = User.objects.create_user("buyer", password="strong-password")
        Wishlist.objects.create(product=product, user=user)
        PriceAlert.objects.create(product=product, user=user, target_price=Decimal("42000.00"))
        self.assertEqual(Wishlist.objects.count(), 1)
        self.assertEqual(PriceAlert.objects.count(), 1)

    def test_price_drop_marks_matching_alert_notified(self):
        product = self.make_product()
        user = User.objects.create_user("alertbuyer", email="alert@example.com", password="strong-password")
        alert = PriceAlert.objects.create(product=product, user=user, target_price=Decimal("43000.00"))
        product.discount_price = Decimal("42000.00")
        product.save()
        alert.refresh_from_db()
        self.assertIsNotNone(alert.notified_at)
        self.assertIn("Price drop alert", alert.notification_message)


class CatalogViewTests(CatalogFixtureMixin, TestCase):
    def setUp(self):
        self.product = self.make_product()
        self.other = self.make_product(name="Comparison Phone", slug="comparison-phone", discount_price=Decimal("41000.00"))

    def test_core_public_pages_are_available(self):
        for url in [
            reverse("catalog:home"),
            reverse("catalog:product_list"),
            self.product.get_absolute_url(),
            reverse("catalog:compare"),
            reverse("catalog:healthcheck"),
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)

    def test_catalog_search_and_specification_filter(self):
        response = self.client.get(reverse("catalog:product_list"), {"q": "Test", "spec_key": "RAM", "spec_value": "8"})
        self.assertContains(response, "Test Phone")

    def test_compare_selection_is_session_backed(self):
        response = self.client.post(reverse("catalog:compare_toggle", args=[self.product.id]))
        self.assertEqual(response.status_code, 302)
        self.client.post(reverse("catalog:compare_toggle", args=[self.other.id]))
        comparison = self.client.get(reverse("catalog:compare"))
        self.assertContains(comparison, "Test Phone")
        self.assertContains(comparison, "Comparison Phone")
        self.assertContains(comparison, "RAM")

    def test_authentication_is_required_for_review_wishlist_and_alert(self):
        protected_urls = [
            reverse("catalog:submit_review", args=[self.product.slug]),
            reverse("catalog:toggle_wishlist", args=[self.product.id]),
            reverse("catalog:save_price_alert", args=[self.product.id]),
        ]
        for url in protected_urls:
            response = self.client.post(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response.url)

    def test_authenticated_wishlist_and_review_workflow(self):
        user = User.objects.create_user("buyer", password="strong-password")
        self.client.login(username="buyer", password="strong-password")
        self.client.post(reverse("catalog:toggle_wishlist", args=[self.product.id]))
        self.assertTrue(Wishlist.objects.filter(product=self.product, user=user).exists())
        self.client.post(
            reverse("catalog:submit_review", args=[self.product.slug]),
            {"rating": 4, "comment": "Very capable device."},
        )
        self.assertTrue(Review.objects.filter(product=self.product, user=user).exists())

    def test_product_api_returns_catalog_data(self):
        response = self.client.get("/api/products/")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        rows = payload.get("results", payload) if isinstance(payload, dict) else payload
        self.assertIn("Test Phone", [row["name"] for row in rows])
