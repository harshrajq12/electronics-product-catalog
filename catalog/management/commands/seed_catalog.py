"""Seed realistic electronics products for local demos and a new deployment."""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify

from catalog.models import Brand, Category, PriceHistory, Product, ProductSpecification, Review


CATEGORIES = [
    ("Smartphones", "smartphones", "Pocket-ready devices for work, photography, and entertainment.", "▣"),
    ("Laptops", "laptops", "Performance laptops for creators, learners, and professionals.", "▰"),
    ("Audio", "audio", "Immersive headphones, earbuds, and portable speakers.", "◉"),
    ("Monitors", "monitors", "High-fidelity displays for work, play, and color-critical work.", "▤"),
    ("Cameras", "cameras", "Cameras and lenses for everyday and professional storytelling.", "◐"),
    ("Gaming", "gaming", "Responsive gear for competitive and casual gaming setups.", "⌘"),
    ("Wearables", "wearables", "Health, fitness, and notification companions.", "◌"),
    ("Accessories", "accessories", "Useful peripherals that complete a great workstation.", "◇"),
]

BRANDS = [
    ("Apple", "https://www.apple.com", "Premium consumer technology with a connected ecosystem."),
    ("Samsung", "https://www.samsung.com", "Innovative displays, mobile devices, and consumer electronics."),
    ("Sony", "https://www.sony.com", "Audio and imaging technology built for creators."),
    ("Dell", "https://www.dell.com", "Dependable computing for work and play."),
    ("Lenovo", "https://www.lenovo.com", "Versatile laptops and productivity hardware."),
    ("ASUS", "https://www.asus.com", "High-performance gaming and creator-focused devices."),
    ("Canon", "https://www.canon.com", "Trusted cameras and imaging equipment."),
    ("Bose", "https://www.bose.com", "Comfortable, detailed personal audio."),
    ("Google", "https://store.google.com", "Helpful devices designed around Google services."),
    ("Logitech", "https://www.logitech.com", "Ergonomic peripherals and collaboration tools."),
]

# category, brand, product name, list price, offer price, stock, featured
PRODUCTS = [
    ("smartphones", "Apple", "iPhone 16 Pro", 119900, 112900, 18, True),
    ("smartphones", "Samsung", "Galaxy S24 Ultra", 129999, 119999, 21, True),
    ("smartphones", "Google", "Pixel 9 Pro", 109999, 101999, 14, True),
    ("smartphones", "Samsung", "Galaxy Z Flip 6", 109999, 99999, 9, False),
    ("smartphones", "Apple", "iPhone 15", 79900, 71900, 27, False),
    ("smartphones", "Google", "Pixel 8a", 52999, 47999, 33, False),
    ("smartphones", "Samsung", "Galaxy A55", 42999, 38999, 26, False),
    ("laptops", "Apple", "MacBook Air M3", 114900, 104900, 16, True),
    ("laptops", "Dell", "XPS 14 Creator", 164990, 154990, 8, True),
    ("laptops", "Lenovo", "ThinkPad X1 Carbon", 149990, 139990, 11, False),
    ("laptops", "ASUS", "ROG Zephyrus G16", 179990, 169990, 7, True),
    ("laptops", "Apple", "MacBook Pro 14 M3 Pro", 199900, 189900, 10, False),
    ("laptops", "Dell", "Inspiron 14 Plus", 94990, 87990, 19, False),
    ("laptops", "Lenovo", "Yoga Slim 7i", 99990, 92990, 13, False),
    ("audio", "Sony", "WH-1000XM5", 34990, 29990, 39, True),
    ("audio", "Bose", "QuietComfort Ultra", 35900, 31900, 22, True),
    ("audio", "Apple", "AirPods Pro 2", 24900, 21900, 34, True),
    ("audio", "Samsung", "Galaxy Buds3 Pro", 19999, 17999, 30, False),
    ("audio", "Sony", "SRS-XG300 Speaker", 24990, 20990, 15, False),
    ("audio", "Bose", "SoundLink Flex", 15900, 13900, 42, False),
    ("audio", "Google", "Pixel Buds Pro 2", 22999, 19999, 29, False),
    ("monitors", "Dell", "UltraSharp U2723QE", 65990, 58990, 12, True),
    ("monitors", "Samsung", "Odyssey G7 32", 62999, 55999, 17, True),
    ("monitors", "ASUS", "ProArt PA329CV", 71990, 64990, 8, False),
    ("monitors", "Apple", "Studio Display", 159900, 149900, 5, False),
    ("monitors", "Dell", "S2722QC 4K", 42990, 37990, 24, False),
    ("monitors", "Samsung", "Smart Monitor M8", 49999, 44999, 18, False),
    ("monitors", "ASUS", "TUF VG27AQ", 38990, 33990, 21, False),
    ("cameras", "Canon", "EOS R8 Mirrorless", 149995, 139995, 6, True),
    ("cameras", "Sony", "Alpha A7 IV", 242490, 229990, 4, True),
    ("cameras", "Canon", "PowerShot V10", 42995, 38995, 20, False),
    ("cameras", "Sony", "ZV-E10 Creator Kit", 79990, 72990, 12, False),
    ("cameras", "Canon", "RF 50mm F1.8 STM", 19995, 17995, 25, False),
    ("cameras", "Sony", "FE 24-70mm F2.8 GM II", 214990, 204990, 3, False),
    ("cameras", "Canon", "EOS R50 Vlogger Kit", 74995, 69995, 14, False),
    ("gaming", "ASUS", "ROG Ally X", 89990, 83990, 13, True),
    ("gaming", "Sony", "PlayStation 5 Slim", 54990, 49990, 26, True),
    ("gaming", "Logitech", "G Pro X Superlight 2", 15995, 13995, 44, False),
    ("gaming", "ASUS", "ROG Swift OLED PG27AQDM", 99990, 89990, 7, False),
    ("gaming", "Sony", "DualSense Edge", 19990, 17990, 17, False),
    ("gaming", "Logitech", "G915 TKL Keyboard", 22995, 19995, 31, False),
    ("gaming", "ASUS", "TUF Gaming H3 Wireless", 8990, 7490, 38, False),
    ("wearables", "Apple", "Apple Watch Series 10", 46900, 42900, 28, True),
    ("wearables", "Samsung", "Galaxy Watch Ultra", 59999, 54999, 15, True),
    ("wearables", "Google", "Pixel Watch 3", 39999, 36999, 24, False),
    ("wearables", "Samsung", "Galaxy Ring", 38999, 35999, 16, False),
    ("wearables", "Apple", "Apple Watch SE", 29900, 26900, 32, False),
    ("wearables", "Google", "Fitbit Charge 6", 14999, 12999, 50, False),
    ("wearables", "Sony", "LinkBuds Fit", 19990, 17990, 19, False),
    ("accessories", "Logitech", "MX Master 3S", 10995, 9495, 46, True),
    ("accessories", "Apple", "Magic Keyboard with Touch ID", 14900, 12900, 22, False),
    ("accessories", "Samsung", "T7 Shield 1TB SSD", 10999, 8999, 41, False),
    ("accessories", "Sony", "ECM-W2BT Wireless Mic", 15990, 13990, 11, False),
    ("accessories", "Logitech", "Brio 4K Webcam", 16995, 14995, 27, False),
    ("accessories", "ASUS", "ROG 100W USB-C Charger", 6990, 5990, 33, False),
    ("accessories", "Dell", "Thunderbolt Dock WD22TB4", 28990, 25990, 10, False),
]


def specifications_for(category: str, index: int) -> dict[str, str]:
    """Create comparison-friendly specifications appropriate to each device family."""
    suffix = index % 3
    specs = {
        "smartphones": {
            "Processor": ["A18 Pro", "Snapdragon 8 Gen 3", "Google Tensor G4"][suffix],
            "RAM": ["8 GB", "12 GB", "16 GB"][suffix],
            "Storage": ["128 GB", "256 GB", "512 GB"][suffix],
            "Display": ["6.1-inch OLED", "6.7-inch AMOLED", "6.8-inch LTPO OLED"][suffix],
            "Camera": ["48 MP main", "50 MP triple camera", "50 MP AI camera"][suffix],
            "Battery": ["3,600 mAh", "5,000 mAh", "4,700 mAh"][suffix],
        },
        "laptops": {
            "Processor": ["Apple M3", "Intel Core Ultra 7", "AMD Ryzen 9"][suffix],
            "Memory": ["16 GB", "32 GB", "24 GB"][suffix],
            "Storage": ["512 GB SSD", "1 TB SSD", "2 TB SSD"][suffix],
            "Display": ["14-inch 2.8K", "16-inch OLED", "14-inch Retina"][suffix],
            "Graphics": ["Integrated GPU", "RTX 4060", "M3 Pro GPU"][suffix],
            "Weight": ["1.24 kg", "1.59 kg", "1.82 kg"][suffix],
        },
        "audio": {
            "Driver": ["30 mm dynamic", "40 mm dynamic", "11 mm dual driver"][suffix],
            "Noise cancellation": ["Adaptive ANC", "Hybrid ANC", "AI ANC"][suffix],
            "Battery": ["24 hours", "30 hours", "40 hours"][suffix],
            "Bluetooth": ["5.2", "5.3", "5.4"][suffix],
            "Codec": ["AAC", "LDAC", "LC3"][suffix],
            "Weight": ["180 g", "250 g", "310 g"][suffix],
        },
        "monitors": {
            "Panel": ["IPS", "OLED", "VA"][suffix],
            "Resolution": ["2560 × 1440", "3840 × 2160", "5120 × 2880"][suffix],
            "Refresh rate": ["144 Hz", "165 Hz", "240 Hz"][suffix],
            "Response time": ["5 ms", "1 ms", "0.03 ms"][suffix],
            "Color coverage": ["99% sRGB", "98% DCI-P3", "99% Adobe RGB"][suffix],
            "USB-C power": ["65 W", "90 W", "96 W"][suffix],
        },
        "cameras": {
            "Sensor": ["24.2 MP full-frame", "33 MP full-frame", "APS-C 26 MP"][suffix],
            "Video": ["4K 60p", "4K 120p", "6K oversampled 4K"][suffix],
            "Stabilization": ["5-axis IBIS", "Digital stabilization", "Lens stabilization"][suffix],
            "Autofocus": ["Human/animal eye AF", "AI subject tracking", "Dual Pixel AF"][suffix],
            "Mount": ["RF", "E-mount", "RF-S"][suffix],
            "Weight": ["414 g", "658 g", "503 g"][suffix],
        },
        "gaming": {
            "Processor": ["AMD Ryzen Z1 Extreme", "Custom AMD Zen 2", "ARM 64-bit"][suffix],
            "Graphics": ["RDNA 3", "AMD RDNA 2", "NVIDIA Lightspeed"][suffix],
            "Refresh rate": ["120 Hz", "144 Hz", "240 Hz"][suffix],
            "Connectivity": ["Wi-Fi 6E", "Wi-Fi 6", "Bluetooth 5.3"][suffix],
            "Battery": ["80 Wh", "50 Wh", "30 hours"][suffix],
            "Warranty": ["1 year", "2 years", "3 years"][suffix],
        },
        "wearables": {
            "Display": ["AMOLED", "Always-On Retina", "LTPO OLED"][suffix],
            "Battery": ["24 hours", "36 hours", "7 days"][suffix],
            "Health sensors": ["Heart rate, SpO₂", "ECG, temperature", "Stress, sleep, GPS"][suffix],
            "Water resistance": ["5 ATM", "10 ATM", "IP68"][suffix],
            "GPS": ["Dual-band", "Built-in", "Connected GPS"][suffix],
            "Case": ["Aluminium", "Titanium", "Stainless steel"][suffix],
        },
        "accessories": {
            "Connectivity": ["Bluetooth 5.3", "USB-C", "Thunderbolt 4"][suffix],
            "Compatibility": ["macOS and Windows", "Universal", "USB-C devices"][suffix],
            "Battery / power": ["70 days", "100 W", "Bus-powered"][suffix],
            "Warranty": ["1 year", "2 years", "3 years"][suffix],
            "Finish": ["Graphite", "Silver", "Black"][suffix],
            "Weight": ["141 g", "280 g", "420 g"][suffix],
        },
    }
    return specs[category]


class Command(BaseCommand):
    help = "Create 56 catalog products, specifications, price histories, and demo reviews."

    def add_arguments(self, parser):
        parser.add_argument(
            "--if-empty",
            action="store_true",
            help="Do nothing when at least one product already exists.",
        )

    def handle(self, *args, **options):
        if options["if_empty"] and Product.objects.exists():
            self.stdout.write(self.style.WARNING("Catalog already contains products; seed skipped."))
            return

        categories = {}
        for name, slug, description, icon in CATEGORIES:
            category, _ = Category.objects.update_or_create(
                slug=slug,
                defaults={"name": name, "description": description, "icon": icon},
            )
            categories[slug] = category

        brands = {}
        for name, website, description in BRANDS:
            brand, _ = Brand.objects.update_or_create(
                name=name,
                defaults={"website": website, "description": description},
            )
            brands[name] = brand

        now = timezone.now()
        created_count = 0
        products_by_index = []
        for index, (category_slug, brand_name, name, price, discount, stock, featured) in enumerate(PRODUCTS):
            product, created = Product.objects.update_or_create(
                slug=slugify(name),
                defaults={
                    "name": name,
                    "category": categories[category_slug],
                    "brand": brands[brand_name],
                    "description": (
                        f"{name} pairs thoughtful engineering with dependable everyday performance. "
                        "Explore its full technical specification set, price history, and customer reviews."
                    ),
                    "price": Decimal(str(price)),
                    "discount_price": Decimal(str(discount)),
                    "stock": stock,
                    "is_featured": featured,
                    "is_active": True,
                },
            )
            created_count += int(created)
            products_by_index.append(product)

            for key, value in specifications_for(category_slug, index).items():
                ProductSpecification.objects.update_or_create(product=product, key=key, defaults={"value": value})

            if not product.price_history.exists():
                current_price = Decimal(str(discount))
                history = [
                    (current_price + Decimal("8500"), current_price + Decimal("6000"), 75),
                    (current_price + Decimal("6000"), current_price + Decimal("3000"), 45),
                    (current_price + Decimal("3000"), current_price + Decimal("1200"), 18),
                    (current_price + Decimal("1200"), current_price, 1),
                ]
                for old_price, new_price, days_ago in history:
                    PriceHistory.objects.create(
                        product=product,
                        old_price=max(old_price, current_price),
                        new_price=new_price,
                        changed_at=now - timedelta(days=days_ago),
                    )

        user_model = get_user_model()
        demo_user, _ = user_model.objects.get_or_create(
            username="demo",
            defaults={"email": "demo@example.com", "first_name": "Demo"},
        )
        demo_user.set_password("DemoPass123!")
        demo_user.save()
        reviewer, _ = user_model.objects.get_or_create(
            username="techreviewer",
            defaults={"email": "reviewer@example.com", "first_name": "Tech"},
        )
        reviewer.set_password("ReviewPass123!")
        reviewer.save()

        review_comments = [
            (5, "Excellent build quality and a very polished experience. The specification details are accurate."),
            (4, "Great value after the current price drop. Setup was quick and performance is reliable."),
        ]
        for index, product in enumerate(products_by_index[:12]):
            rating, comment = review_comments[index % len(review_comments)]
            Review.objects.update_or_create(
                product=product,
                user=demo_user if index % 2 == 0 else reviewer,
                defaults={"rating": rating, "comment": comment},
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Catalog ready: {Product.objects.count()} products, {Category.objects.count()} categories, "
                f"{Brand.objects.count()} brands ({created_count} products created this run)."
            )
        )
