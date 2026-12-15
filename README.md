# ElectroHub — Electronics Product Catalog

> **Internship task:** Electronics Product Catalog · **Task ID:** `PY-EC-005` · **Student code:** `DAS-EC-005`

ElectroHub is a responsive, database-driven electronics catalog built with Django, Django REST Framework, and MySQL. It helps shoppers browse product specifications, compare several devices side by side, follow price history, save items, submit reviews, and create target-price alerts.

## Project links

| Resource | Link |
| --- | --- |
| Live application | [web-production-007015af.up.railway.app](https://web-production-007015af.up.railway.app) |
| GitHub repository | [harshrajq12/electronics-product-catalog](https://github.com/harshrajq12/electronics-product-catalog) |
| YouTube demonstration | To be added after recording |
| Internship task/submission portal | [freeinternships.in/blog](https://www.freeinternships.in/blog/) |

> The required internship link above must also be included in the YouTube video description.

## Implemented features

- **Electronics catalog:** 56 seeded products, 8 categories, 10 brands, prices, discounts, stock, product cards, and technical specifications.
- **Advanced discovery:** keyword search; category, brand, price range, and specification filtering; sorting and pagination.
- **Side-by-side comparison:** compare up to four products and visually highlight specifications that differ.
- **Product detail pages:** full specification tables, ratings, availability, related products, and a Chart.js price-history graph.
- **Price tracking and alerts:** `PriceHistory` records price changes; authenticated users create target-price alerts; qualifying alerts create a visible notification and email simulation through Django’s configured mail backend.
- **Accounts, reviews, and wishlist:** registration/login, one review per user/product, calculated average ratings, saved products, and alert management.
- **Django admin and REST API:** CRUD-ready Django admin plus a read-only DRF endpoint at `/api/products/`.
- **Responsive design:** Bootstrap 5 foundation with custom desktop and mobile layouts.
- **Verification:** automated model, view, comparison, authentication, and API tests.

## Technology stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3.12, Django 4.2 LTS, Django REST Framework |
| Database | MySQL 8.x, Django ORM, PyMySQL |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript, Chart.js |
| Production | Gunicorn, WhiteNoise, Docker, Railway + Railway MySQL |
| Testing | Django `TestCase` suite |

## Database design

The core entities follow the task specification:

```text
Category ─┐
          ├── Product ─── ProductSpecification
Brand ────┘      │  ├── ProductImage
                 │  ├── PriceHistory
                 │  ├── Review ───── User
                 │  ├── Wishlist ─── User
                 │  └── PriceAlert ─ User
```

The committed [`database.sql`](database.sql) is a MySQL schema-and-data export generated from the local isolated MySQL instance.

## Local setup (macOS / Apple Silicon)

Prerequisites:

- Python 3.12 (`brew install python@3.12` if missing)
- MySQL 8.4 (`brew install mysql@8.4`)
- Git

```bash
git clone <repository-url>
cd electronics-product-catalog
./scripts/run-local-macos.sh
```

The helper script creates `.venv`, copies `.env.example` to `.env` if needed, starts an isolated MySQL server on port `3308`, applies migrations, seeds the catalog, and launches the site at [http://127.0.0.1:8000](http://127.0.0.1:8000).

It never uses or overwrites a normal Homebrew MySQL database. The project-local database files live in `.local-mysql/` and are intentionally excluded from Git.

### Manual setup

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
./scripts/local-mysql.sh start
.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_catalog --if-empty
.venv/bin/python manage.py runserver
```

### Demo account

After seeding, use the following non-administrative demo account to demonstrate reviews, wishlists, and price alerts:

```text
Username: demo
Password: DemoPass123!
```

To inspect Django admin locally, create your own administrator account:

```bash
.venv/bin/python manage.py createsuperuser
```

## Environment variables

Copy `.env.example` to `.env` locally. Never commit `.env`.

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` / `SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` / `DEBUG` | `true` locally, `false` in production |
| `DJANGO_ALLOWED_HOSTS` / `ALLOWED_HOSTS` | Comma-separated hosts |
| `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, `MYSQL_PORT` | Local MySQL connection |
| `DATABASE_URL` or `MYSQL_URL` | Production MySQL URL, including Railway’s MySQL service URL |
| `RAILWAY_PUBLIC_DOMAIN` | Railway-provided public hostname |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated trusted HTTPS origins |
| `EMAIL_BACKEND`, `DEFAULT_FROM_EMAIL` | Price-alert email behavior |

## Tests and quality checks

```bash
.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check
.venv/bin/python manage.py test
```

The test suite covers pricing, price history, review-rating summaries, wishlist/alert uniqueness, public pages, filtering, session-backed comparison, authentication gates, authenticated workflows, and the REST API.

## Database dump

After migrations and seed data are present, refresh the required SQL dump with:

```bash
./scripts/export_database.sh
```

This writes `database.sql` using `mysqldump` and includes both the schema and demo catalog data.

## Deployment

The project is live at [web-production-007015af.up.railway.app](https://web-production-007015af.up.railway.app). Its JSON health check is available at [/health/](https://web-production-007015af.up.railway.app/health/).

The project contains a production `Dockerfile` and `scripts/start-production.sh` for Railway. See [docs/railway-deployment.md](docs/railway-deployment.md) for the exact MySQL service, variable, build, domain, and verification steps.

## Submission evidence

- [Project report source](docs/project-report.md) and `docs/submission/Electronics_Product_Catalog_Project_Report.pdf`
- [Demo video script](docs/demo-script.md)
- [Blog-post draft](docs/blog-post-draft.md)
- [Screenshot plan](docs/screenshot-plan.md)
- [Submission checklist](SUBMISSION.md)
- `docs/submission/screenshots/` — at least seven labelled desktop/mobile screenshots
- `database.sql` — required MySQL dump

## Required internship link

The evaluator requested this link in both the repository README and YouTube description:

**https://www.freeinternships.in/blog/**

---

Built for the Data Alcott Systems Python Full Stack Internship task, `PY-EC-005`.
