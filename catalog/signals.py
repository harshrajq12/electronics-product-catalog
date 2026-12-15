"""Signals that maintain ratings and simulate price-alert notifications."""
from decimal import Decimal

from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Avg, Count
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver
from django.utils import timezone

from .models import PriceAlert, PriceHistory, Product, Review


def refresh_product_rating(product_id: int) -> None:
    aggregates = Review.objects.filter(product_id=product_id).aggregate(
        average=Avg("rating"), total=Count("id")
    )
    Product.objects.filter(pk=product_id).update(
        average_rating=aggregates["average"] or Decimal("0.00"),
        total_reviews=aggregates["total"],
    )


@receiver(post_save, sender=Review)
def update_rating_after_review(sender, instance: Review, **kwargs) -> None:
    refresh_product_rating(instance.product_id)


@receiver(post_delete, sender=Review)
def update_rating_after_review_delete(sender, instance: Review, **kwargs) -> None:
    refresh_product_rating(instance.product_id)


@receiver(post_save, sender=PriceHistory)
def notify_eligible_price_alerts(sender, instance: PriceHistory, created: bool, **kwargs) -> None:
    """Mark matching alerts and send an email through Django's configured backend.

    Development uses Django's console backend, so this feature is both safe and
    demonstrable without an external email account. A production SMTP backend can
    be configured with normal Django environment variables.
    """
    if not created:
        return

    eligible_alerts = PriceAlert.objects.filter(
        product=instance.product,
        is_active=True,
        notified_at__isnull=True,
        target_price__gte=instance.new_price,
    ).select_related("user", "product")

    for alert in eligible_alerts:
        message = (
            f"Price drop alert: {alert.product.name} is now ₹{instance.new_price}, "
            f"meeting your target of ₹{alert.target_price}."
        )
        alert.notified_at = timezone.now()
        alert.notification_message = message
        alert.save(update_fields=["notified_at", "notification_message"])
        if alert.user.email:
            send_mail(
                subject=f"Price drop: {alert.product.name}",
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[alert.user.email],
                fail_silently=True,
            )
