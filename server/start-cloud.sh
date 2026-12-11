#!/bin/sh
set -eu

echo "===== DJANGO MIGRATIONS ====="
python manage.py migrate --noinput

echo "===== SEED CAR DATABASE ====="
python seed_cloud.py

echo "===== COLLECT STATIC FILES ====="
python manage.py collectstatic --noinput

echo "===== START GUNICORN ====="

exec gunicorn djangoproj.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 1 \
    --threads 4 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -
