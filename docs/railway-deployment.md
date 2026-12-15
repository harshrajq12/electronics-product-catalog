# Railway deployment guide

This repository deploys with the included `Dockerfile`, Gunicorn, WhiteNoise, and a private Railway MySQL service. The Dockerfile is used instead of legacy Railway configuration files.

## Current deployment

- Live application: https://web-production-007015af.up.railway.app
- Health endpoint: https://web-production-007015af.up.railway.app/health/
- Database: a private Railway MySQL service, referenced only inside the Railway project

## 1. Create the Railway project

1. Sign in to Railway and choose **New Project → Deploy from GitHub repo**.
2. Select the public `electronics-product-catalog` repository.
3. In the same Railway project, choose **New → Database → MySQL**.
4. Keep the MySQL service private; the Django service accesses it internally.

## 2. Add application variables

In the Django application service’s Variables tab, add:

```text
MYSQL_URL=${{MySQL.MYSQL_URL}}
DJANGO_SECRET_KEY=<a unique long production value generated in Railway>
DJANGO_DEBUG=False
```

`MYSQL_URL` is recognized automatically by `config/settings.py`. The settings file also supports `DATABASE_URL` if another MySQL provider is used. Railway supplies `RAILWAY_PUBLIC_DOMAIN` after a domain is generated; the settings file adds it to `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS` automatically.

## 3. Deploy and initialize data

The Docker build installs the Python dependencies and collects static assets. At runtime, `scripts/start-production.sh` applies migrations, seeds the catalog only if it is empty, then starts Gunicorn.

If you prefer Railway’s pre-deploy command, use:

```bash
python manage.py migrate --noinput && python manage.py seed_catalog --if-empty
```

The normal startup script remains safe and idempotent if the pre-deploy command is configured.

## 4. Create a public domain

In **Settings → Networking**, generate a Railway domain. The app reads Railway's generated `RAILWAY_PUBLIC_DOMAIN`, so no domain or CSRF value is committed to the repository.

## 5. Verify the live application

Check these URLs after deployment:

```text
/
/products/
/products/iphone-16-pro/          (or any current seeded slug)
/compare/
/api/products/
/health/
```

The health endpoint returns JSON when the Django service is reachable:

```json
{"status": "ok", "service": "electronics-product-catalog"}
```

## 6. Production notes

- Never put a live database password or Django secret key in Git.
- Do not create a shared known administrator account on the public deployment. Use Railway’s shell and `python manage.py createsuperuser` only if an admin login is needed.
- Demo account credentials exist for project-feature demonstrations; visitors can also create their own account.
- Price-alert email uses Django’s configured email backend. The default console backend demonstrates the feature safely. Configure SMTP environment variables only if real email delivery is desired.

## Official Railway references

- [Railway Django guide](https://railway.com/guides/django)
- [Railway MySQL documentation](https://docs.railway.com/databases/mysql)
- [Railway variables and service references](https://docs.railway.com/variables)
