#!/usr/bin/env bash
# Export the local MySQL schema and seeded demo data as the required database.sql.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_ROOT"

if [[ -f .env ]]; then
  set -a
  source .env
  set +a
fi

MYSQL_PREFIX="${MYSQL_PREFIX:-/opt/homebrew/opt/mysql@8.4}"
MYSQL_BIN="$MYSQL_PREFIX/bin"
MYSQL_PORT="${MYSQL_PORT:-3308}"
MYSQL_DATABASE="${MYSQL_DATABASE:-electronics_catalog}"

"$PROJECT_ROOT/scripts/local-mysql.sh" start
"$MYSQL_BIN/mysqldump" --protocol=TCP -h 127.0.0.1 -P "$MYSQL_PORT" -u root \
  --add-drop-table --skip-comments --single-transaction --routines --events \
  --ignore-table="$MYSQL_DATABASE.django_session" --ignore-table="$MYSQL_DATABASE.django_admin_log" \
  --databases "$MYSQL_DATABASE" --result-file="$PROJECT_ROOT/database.sql"
echo "Wrote $PROJECT_ROOT/database.sql"
