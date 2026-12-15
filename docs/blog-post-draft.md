# Blog post draft — Electronics Product Catalog — DAS-EC-005

Use this as the final copy-and-paste draft for the internship blog. It is a draft only; it has **not** been published.

## Form fields

| Field | Value |
| --- | --- |
| Blog post title | `Electronics Product Catalog - DAS-EC-005` |
| Category | `Task Submit` |
| Internship type | `Python Full Stack Internship` |
| Tags | `Django, Python, MySQL, Django REST Framework, Electronics Catalog, Product Comparison, Bootstrap, Chart.js, Railway Deployment, Internship Task` |
| Excerpt | `Built and deployed a Django and MySQL electronics product catalog with product comparison, technical specifications, price history, price alerts, ratings, reviews, wishlist support, and responsive search/filtering.` |

## Blog content

## Electronics Product Catalog — DAS-EC-005

**Student:** Harsh Raj (`DAS-EC-005`)<br>
**Task ID:** `PY-EC-005`<br>
**Domain:** Python Full Stack Internship

### Project overview

I built **ElectroHub**, a responsive electronics product catalog using Django, Django REST Framework, and MySQL. The application helps users research devices through detailed specifications, product comparisons, price history, ratings and reviews, wishlists, and target-price alerts.

### Technologies used

- Python 3.12 and Django 4.2 LTS
- Django REST Framework and Django ORM
- MySQL 8.x and PyMySQL
- HTML5, CSS3, Bootstrap 5, JavaScript, and Chart.js
- Docker, Gunicorn, WhiteNoise, Railway, and Railway MySQL

### Features implemented

- 56 seeded products across 8 categories and 10 brands
- Keyword search, category/brand filters, price filters, specification filters, sorting, and pagination
- Side-by-side comparison for up to four products, with different specifications highlighted
- Product detail pages with availability, discounts, specifications, ratings, reviews, related products, and a price-history chart
- Authentication, one review per user/product, wishlist, and target-price alerts
- Django admin CRUD support and a public REST API at `/api/products/`
- Responsive desktop and mobile interface

### Project links

- **GitHub repository:** https://github.com/harshrajq12/electronics-product-catalog
- **Live application:** https://web-production-007015af.up.railway.app
- **Health check:** https://web-production-007015af.up.railway.app/health/
- **YouTube demonstration:** `ADD_YOUR_YOUTUBE_LINK_HERE`
- **Internship blog portal:** https://www.freeinternships.in/blog/

### Verification

The application was tested locally and in production. Django system checks and migrations passed, and the test suite completed with 11 passing tests. The Railway deployment uses a private Railway MySQL database; migrations, catalog seed data, static files, and Gunicorn startup run successfully in production.

### Outcome

The project was completed as a full-stack product catalog with the required database-backed features, public source repository, live Railway deployment, database dump, report, screenshots, and API documentation.

## Screenshots to upload

Upload at least seven of the following files from `docs/submission/screenshots/` when creating the post:

1. `01-home-desktop.png`
2. `02-catalog-search-filter.png`
3. `03-product-detail-specifications.png`
4. `04-product-comparison.png`
5. `05-price-history-alert.png`
6. `06-review-wishlist-authenticated.png`
7. `07-admin-crud-mysql.png`
8. `08-mobile-responsive.png`
9. `09-api-products.png`

## Before submitting

1. Replace `ADD_YOUR_YOUTUBE_LINK_HERE` with the uploaded video URL.
2. Upload at least seven screenshots listed above.
3. Confirm the category is **Task Submit** and the internship type is **Python Full Stack Internship**.
4. Publish only after checking the GitHub, live-site, and YouTube links open correctly.
5. Copy the published blog URL back into `README.md` and `SUBMISSION.md`.
