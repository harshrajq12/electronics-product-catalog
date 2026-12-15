#!/usr/bin/env bash
# Start ElectroHub locally with its own MySQL instance and seeded demo data.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

if [[ ! -x .venv/bin/python ]]; then
  PYTHON_BIN="${PYTHON_BIN:-python3.12}"
  "$PYTHON_BIN" -m venv .venv
  .venv/bin/pip install --upgrade pip
  .venv/bin/pip install -r requirements.txt
fi

if [[ ! -f .env ]]; then
  cp .env.example .env
  echo "Created .env from .env.example for local development."
fi

set -a
source .env
set +a

"$PROJECT_ROOT/scripts/local-mysql.sh" start
.venv/bin/python manage.py migrate --noinput
.venv/bin/python manage.py seed_catalog --if-empty

echo "Opening ElectroHub at http://127.0.0.1:8000"
exec .venv/bin/python manage.py runserver 127.0.0.1:8000
