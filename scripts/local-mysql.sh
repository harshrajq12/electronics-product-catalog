#!/usr/bin/env bash
# Run an isolated MySQL 8.4 instance for this repository on macOS.
# It uses port 3308 so it does not interfere with Project 1 (port 3307) or a
# normal Homebrew MySQL service.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MYSQL_PREFIX="${MYSQL_PREFIX:-/opt/homebrew/opt/mysql@8.4}"
MYSQL_BIN="$MYSQL_PREFIX/bin"
MYSQL_HOME="$PROJECT_ROOT/.local-mysql"
MYSQL_DATA="$MYSQL_HOME/data"
# macOS/MySQL limits UNIX socket paths to 103 characters. The project lives
# under a descriptive folder name, so keep only the transient socket in /tmp;
# the actual database data remains isolated inside .local-mysql.
MYSQL_SOCKET="${MYSQL_SOCKET:-/tmp/electrohub-mysql-3308.sock}"
MYSQL_PID="$MYSQL_HOME/mysql.pid"
MYSQL_LOG="$MYSQL_HOME/mysql.err"
MYSQL_PORT="${MYSQL_PORT:-3308}"
MYSQL_DATABASE="${MYSQL_DATABASE:-electronics_catalog}"
MYSQL_USER="${MYSQL_USER:-electronics_user}"
MYSQL_PASSWORD="${MYSQL_PASSWORD:-electronics_password}"

if [[ ! -x "$MYSQL_BIN/mysqld" ]]; then
  echo "MySQL 8.4 is required. Install it with: brew install mysql@8.4" >&2
  exit 1
fi

is_ready() {
  "$MYSQL_BIN/mysqladmin" --protocol=TCP -h 127.0.0.1 -P "$MYSQL_PORT" -u root ping >/dev/null 2>&1
}

initialize() {
  if [[ -d "$MYSQL_DATA/mysql" ]]; then
    return
  fi
  mkdir -p "$MYSQL_HOME"
  "$MYSQL_BIN/mysqld" --no-defaults --initialize-insecure \
    --basedir="$MYSQL_PREFIX" \
    --datadir="$MYSQL_DATA" \
    --log-error="$MYSQL_LOG"
}

configure_database() {
  "$MYSQL_BIN/mysql" --protocol=TCP -h 127.0.0.1 -P "$MYSQL_PORT" -u root -e \
    "CREATE DATABASE IF NOT EXISTS \`$MYSQL_DATABASE\` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci; CREATE USER IF NOT EXISTS '$MYSQL_USER'@'127.0.0.1' IDENTIFIED BY '$MYSQL_PASSWORD'; GRANT ALL PRIVILEGES ON \`$MYSQL_DATABASE\`.* TO '$MYSQL_USER'@'127.0.0.1'; GRANT ALL PRIVILEGES ON \`test_$MYSQL_DATABASE\`.* TO '$MYSQL_USER'@'127.0.0.1'; GRANT CREATE, DROP ON *.* TO '$MYSQL_USER'@'127.0.0.1'; FLUSH PRIVILEGES;"
}

start() {
  initialize
  if is_ready; then
    configure_database
    echo "Project MySQL is already running on 127.0.0.1:$MYSQL_PORT"
    return
  fi
  "$MYSQL_BIN/mysqld" --no-defaults --daemonize \
    --basedir="$MYSQL_PREFIX" \
    --datadir="$MYSQL_DATA" \
    --socket="$MYSQL_SOCKET" \
    --pid-file="$MYSQL_PID" \
    --log-error="$MYSQL_LOG" \
    --port="$MYSQL_PORT" \
    --bind-address=127.0.0.1 \
    --character-set-server=utf8mb4 \
    --collation-server=utf8mb4_unicode_ci
  for _ in {1..40}; do
    if is_ready; then
      configure_database
      echo "Project MySQL is running on 127.0.0.1:$MYSQL_PORT"
      return
    fi
    sleep 0.25
  done
  echo "Project MySQL did not start. Read $MYSQL_LOG" >&2
  exit 1
}

stop() {
  if is_ready; then
    "$MYSQL_BIN/mysqladmin" --protocol=TCP -h 127.0.0.1 -P "$MYSQL_PORT" -u root shutdown
    echo "Project MySQL stopped."
  else
    echo "Project MySQL is not running."
  fi
}

status() {
  if is_ready; then
    echo "Project MySQL is running on 127.0.0.1:$MYSQL_PORT"
  else
    echo "Project MySQL is not running."
    exit 1
  fi
}

case "${1:-start}" in
  start) start ;;
  stop) stop ;;
  status) status ;;
  *) echo "Usage: $0 [start|stop|status]" >&2; exit 2 ;;
esac
