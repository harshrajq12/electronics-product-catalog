# Electronics Product Catalog — Project Report

**Student:** Harsh Raj
**Student code:** DAS-EC-005
**Task ID:** PY-EC-005
**Domain:** Python Full Stack Internship

## Objective

The objective was to design and deploy a full-stack electronics catalog that makes product research clearer. The application needed more than a list of items: visitors should be able to inspect technical specifications, compare multiple products, review price movement, save products, submit authenticated ratings, and create target-price alerts.

## Technology Stack

The backend uses Python 3.12, Django 4.2 LTS, Django REST Framework, Django ORM, and MySQL 8.x. The frontend uses HTML5, CSS3, Bootstrap 5, JavaScript, and Chart.js. The production setup uses Docker, Gunicorn, WhiteNoise, Railway, and Railway MySQL.

## Features Implemented

ElectroHub seeds 56 products across eight electronics categories and ten brands. Each product has pricing, discount, stock, detailed specifications, ratings, review totals, and price-history records. The catalog supports keyword search, category/brand selection, price-range filtering, specification filtering, sorting, and pagination.

Users can select up to four products for a side-by-side comparison. The comparison screen marks values that differ, so a buyer can focus on meaningful hardware differences. Product detail pages display a Chart.js history graph, technical specifications, related products, reviews, wishlist actions, and a target-price alert form.

Authentication protects review, wishlist, and alert actions. Review saves update product rating summaries through Django signals. Price changes create `PriceHistory` records, and qualifying `PriceAlert` records receive a visible notification with a configurable Django email simulation. Django admin provides CRUD management, while a read-only REST endpoint exposes the product catalog as JSON.

## Database Design

The relational design consists of `Category`, `Brand`, and `Product` as the catalog foundation. `ProductSpecification` and `ProductImage` extend product information. `PriceHistory` stores previous and current prices. `Review`, `Wishlist`, and `PriceAlert` connect authenticated users to individual products. Unique constraints prevent duplicate reviews, saved products, and price alerts for the same user/product pair. Migrations and a MySQL `database.sql` dump are included in the repository.

## Testing and Deployment

The project includes automated model and view tests covering price calculation/history, rating updates, uniqueness rules, public pages, filters, session-backed comparisons, authentication controls, signed-in workflows, and the API. It can run locally with a project-isolated MySQL 8.4 instance on port 3308. For deployment, Docker installs dependencies, collects static assets, runs migrations and seed data, and serves Django through Gunicorn on Railway with Railway MySQL.

## Learning Outcomes

This project strengthened practical understanding of Django models and migrations, MySQL integration, ORM relationships, authentication, signals, REST serialization, responsive interface design, client-side charting, testing, Git/GitHub project structure, and cloud deployment. It also demonstrated how a clear comparison-focused interface can make a data-heavy catalog easier to use.

## Project Links

- GitHub repository: https://github.com/harshrajq12/electronics-product-catalog
- Live Railway site: https://web-production-007015af.up.railway.app
- YouTube demo: pending recording
- Internship submission portal: https://www.freeinternships.in/blog/
