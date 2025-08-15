#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py collectstatic --noinput || true

# Create superuser if not exists (admin/admin)
python - <<'PY'
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE","twiclone.settings")
import django
django.setup()
from django.contrib.auth.models import User
if not User.objects.filter(username="admin").exists():
    User.objects.create_superuser("admin","admin@example.com","admin")
    print("Created admin:admin")
PY

python manage.py runserver 0.0.0.0:8000
