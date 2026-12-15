#!/usr/bin/env bash
# Railway/production startup. The MySQL service must be attached through MYSQL_URL
# or DATABASE_URL. No known administrator account is created in production.

set -euo pipefail

python manage.py migrate --noinput
python manage.py seed_catalog --if-empty
exec gunicorn config.wsgi:application --bind "0.0.0.0:${PORT:-8000}" --workers 2 --timeout 120 --access-logfile - --error-logfile -
