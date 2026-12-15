"""Views for browsing, comparing, and managing catalog products."""
from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_GET, require_POST

from .forms import PriceAlertForm, RegistrationForm, ReviewForm
from .models import Brand, Category, PriceAlert, Product, ProductSpecification, Review, Wishlist


MAX_COMPARISON_PRODUCTS = 4


def _comparison_ids(request: HttpRequest) -> list[int]:
    """Return valid, unique comparison IDs stored in the visitor's session."""
    raw_ids = request.session.get("comparison_products", [])
    return [int(product_id) for product_id in raw_ids if str(product_id).isdigit()][:MAX_COMPARISON_PRODUCTS]


def _set_comparison_ids(request: HttpRequest, product_ids: list[int]) -> None:
    request.session["comparison_products"] = product_ids[:MAX_COMPARISON_PRODUCTS]
    request.session.modified = True


def _safe_next_url(request: HttpRequest, fallback: str) -> str:
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url and url_has_allowed_host_and_scheme(next_url, {request.get_host()}):
        return next_url
    return fallback


def _catalog_context(request: HttpRequest) -> dict:
    return {
        "categories": Category.objects.all(),
        "brands": Brand.objects.all(),
        "comparison_ids": _comparison_ids(request),
    }


@require_GET
def healthcheck(request: HttpRequest) -> JsonResponse:
    """Small non-authenticated health endpoint for Railway."""
    return JsonResponse({"status": "ok", "service": "electronics-product-catalog"})


@require_GET
def home(request: HttpRequest) -> HttpResponse:
    context = _catalog_context(request)
    context.update(
        {
            "featured_products": Product.objects.filter(is_active=True, is_featured=True)
            .select_related("brand", "category")[:8],
            "latest_products": Product.objects.filter(is_active=True)
            .select_related("brand", "category")[:8],
        }
    )
    return render(request, "catalog/home.html", context)


@require_GET
def product_list(request: HttpRequest, category_slug: str | None = None, brand_id: int | None = None) -> HttpResponse:
    """Catalog browse page with search, price, brand, category, and spec filters."""
    products = Product.objects.filter(is_active=True).select_related("brand", "category").prefetch_related(
        "specifications"
    )

    query = request.GET.get("q", "").strip()
    category = category_slug or request.GET.get("category", "").strip()
    brand = str(brand_id or request.GET.get("brand", "")).strip()
    min_price = request.GET.get("min_price", "").strip()
    max_price = request.GET.get("max_price", "").strip()
    spec_key = request.GET.get("spec_key", "").strip()
    spec_value = request.GET.get("spec_value", "").strip()
    sort = request.GET.get("sort", "featured")

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(brand__name__icontains=query)
            | Q(category__name__icontains=query)
            | Q(specifications__value__icontains=query)
        ).distinct()
    if category:
        products = products.filter(category__slug=category)
    if brand:
        products = products.filter(brand_id=brand)
    if min_price:
        products = products.filter(
            Q(discount_price__gte=min_price) | Q(discount_price__isnull=True, price__gte=min_price)
        )
    if max_price:
        products = products.filter(
            Q(discount_price__lte=max_price) | Q(discount_price__isnull=True, price__lte=max_price)
        )
    if spec_key and spec_value:
        products = products.filter(specifications__key__iexact=spec_key, specifications__value__icontains=spec_value)

    ordering = {
        "price_low": "price",
        "price_high": "-price",
        "rating": "-average_rating",
        "newest": "-created_at",
        "featured": "-is_featured",
    }.get(sort, "-is_featured")
    products = products.order_by(ordering, "name")
    page_obj = Paginator(products, 12).get_page(request.GET.get("page"))

    context = _catalog_context(request)
    context.update(
        {
            "page_obj": page_obj,
            "query": query,
            "selected_category": category,
            "selected_brand": brand,
            "min_price": min_price,
            "max_price": max_price,
            "spec_key": spec_key,
            "spec_value": spec_value,
            "sort": sort,
            "result_count": products.count(),
        }
    )
    return render(request, "catalog/product_list.html", context)


@require_GET
def product_detail(request: HttpRequest, slug: str) -> HttpResponse:
    product = get_object_or_404(
        Product.objects.select_related("brand", "category").prefetch_related("specifications", "images"),
        slug=slug,
        is_active=True,
    )
    price_history = list(product.price_history.order_by("changed_at"))
    history_data = [
        {"date": item.changed_at.strftime("%d %b"), "price": float(item.new_price)} for item in price_history
    ]
    similar_products = (
        Product.objects.filter(category=product.category, is_active=True)
        .exclude(pk=product.pk)
        .select_related("brand", "category")[:4]
    )
    user_review = None
    wishlisted = False
    active_alert = None
    if request.user.is_authenticated:
        user_review = Review.objects.filter(product=product, user=request.user).first()
        wishlisted = Wishlist.objects.filter(product=product, user=request.user).exists()
        active_alert = PriceAlert.objects.filter(product=product, user=request.user).first()

    context = _catalog_context(request)
    context.update(
        {
            "product": product,
            "reviews": product.reviews.select_related("user"),
            "price_history": price_history,
            "history_data": history_data,
            "similar_products": similar_products,
            "review_form": ReviewForm(instance=user_review),
            "user_review": user_review,
            "alert_form": PriceAlertForm(instance=active_alert),
            "wishlisted": wishlisted,
            "active_alert": active_alert,
        }
    )
    return render(request, "catalog/product_detail.html", context)


@require_POST
def compare_toggle(request: HttpRequest, product_id: int) -> HttpResponse:
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    product_ids = _comparison_ids(request)
    if product.pk in product_ids:
        product_ids.remove(product.pk)
        messages.info(request, f"{product.name} was removed from comparison.")
    elif len(product_ids) >= MAX_COMPARISON_PRODUCTS:
        messages.warning(request, f"You can compare up to {MAX_COMPARISON_PRODUCTS} products at one time.")
    else:
        product_ids.append(product.pk)
        messages.success(request, f"{product.name} was added to comparison.")
    _set_comparison_ids(request, product_ids)
    return redirect(_safe_next_url(request, product.get_absolute_url()))


@require_GET
def compare(request: HttpRequest) -> HttpResponse:
    product_ids = _comparison_ids(request)
    query_ids = request.GET.get("products")
    if query_ids:
        product_ids = [int(value) for value in query_ids.split(",") if value.strip().isdigit()][
            :MAX_COMPARISON_PRODUCTS
        ]
        _set_comparison_ids(request, product_ids)

    products_by_id = {
        product.pk: product
        for product in Product.objects.filter(pk__in=product_ids, is_active=True)
        .select_related("brand", "category")
        .prefetch_related("specifications")
    }
    products = [products_by_id[product_id] for product_id in product_ids if product_id in products_by_id]
    spec_keys = sorted({spec.key for product in products for spec in product.specifications.all()})
    comparison_rows = []
    for key in spec_keys:
        values = [next((spec.value for spec in product.specifications.all() if spec.key == key), "—") for product in products]
        comparison_rows.append({"key": key, "values": values, "different": len(set(values)) > 1})

    context = _catalog_context(request)
    context.update({"products": products, "comparison_rows": comparison_rows})
    return render(request, "catalog/compare.html", context)


@require_POST
def clear_comparison(request: HttpRequest) -> HttpResponse:
    _set_comparison_ids(request, [])
    messages.info(request, "Comparison selection cleared.")
    return redirect("catalog:compare")


@login_required
@require_POST
def submit_review(request: HttpRequest, slug: str) -> HttpResponse:
    product = get_object_or_404(Product, slug=slug, is_active=True)
    existing_review = Review.objects.filter(product=product, user=request.user).first()
    form = ReviewForm(request.POST, instance=existing_review)
    if form.is_valid():
        review = form.save(commit=False)
        review.product = product
        review.user = request.user
        review.save()
        messages.success(request, "Your review has been saved. Thanks for sharing your experience!")
    else:
        messages.error(request, "Please correct the review form and try again.")
    return redirect(product.get_absolute_url() + "#reviews")


@login_required
@require_POST
def toggle_wishlist(request: HttpRequest, product_id: int) -> HttpResponse:
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    item = Wishlist.objects.filter(user=request.user, product=product).first()
    if item:
        item.delete()
        messages.info(request, f"{product.name} was removed from your wishlist.")
    else:
        Wishlist.objects.create(user=request.user, product=product)
        messages.success(request, f"{product.name} was saved to your wishlist.")
    return redirect(_safe_next_url(request, product.get_absolute_url()))


@login_required
@require_GET
def wishlist(request: HttpRequest) -> HttpResponse:
    items = Wishlist.objects.filter(user=request.user).select_related("product__brand", "product__category")
    context = _catalog_context(request)
    context["wishlist_items"] = items
    return render(request, "catalog/wishlist.html", context)


@login_required
@require_POST
def save_price_alert(request: HttpRequest, product_id: int) -> HttpResponse:
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    existing_alert = PriceAlert.objects.filter(user=request.user, product=product).first()
    form = PriceAlertForm(request.POST, instance=existing_alert)
    if form.is_valid():
        alert = form.save(commit=False)
        alert.user = request.user
        alert.product = product
        alert.is_active = True
        if product.effective_price <= alert.target_price:
            alert.notification_message = (
                f"Price already meets your target: {product.name} is ₹{product.effective_price}."
            )
        alert.save()
        messages.success(request, "Price alert saved. We will notify you when the target price is met.")
    else:
        messages.error(request, "Enter a valid target price to save an alert.")
    return redirect(product.get_absolute_url() + "#price-alert")


@login_required
@require_POST
def cancel_price_alert(request: HttpRequest, alert_id: int) -> HttpResponse:
    alert = get_object_or_404(PriceAlert, pk=alert_id, user=request.user)
    alert.is_active = False
    alert.save(update_fields=["is_active"])
    messages.info(request, "Price alert paused.")
    return redirect("catalog:alerts")


@login_required
@require_GET
def alerts(request: HttpRequest) -> HttpResponse:
    context = _catalog_context(request)
    context["alerts"] = PriceAlert.objects.filter(user=request.user).select_related("product__brand")
    return render(request, "catalog/alerts.html", context)


@require_GET
def register(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("catalog:home")
    return render(request, "registration/register.html", {"form": RegistrationForm()})


@require_POST
def register_submit(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("catalog:home")
    form = RegistrationForm(request.POST)
    if form.is_valid():
        user: User = form.save()
        login(request, user)
        messages.success(request, "Welcome to ElectroHub! Your account is ready.")
        return redirect("catalog:home")
    return render(request, "registration/register.html", {"form": form}, status=400)
