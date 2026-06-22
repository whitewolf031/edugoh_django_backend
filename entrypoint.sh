#!/bin/sh

set -e

echo "⏳ PostgreSQL kutilmoqda..."
while ! nc -z "$DB_HOST" "$DB_PORT"; do
  sleep 1
done
echo "✅ PostgreSQL tayyor!"

echo "🔄 Migratsiyalar..."
python manage.py migrate --noinput

echo "📦 Static fayllar..."
python manage.py collectstatic --noinput

echo "👤 Superuser tekshirilmoqda..."
python manage.py shell <<EOF
from django.contrib.auth import get_user_model
User = get_user_model()

username = "${DJANGO_SUPERUSER_USERNAME:-admin}"
email    = "${DJANGO_SUPERUSER_EMAIL:-admin@edugoh.uz}"
password = "${DJANGO_SUPERUSER_PASSWORD:-Admin1234!}"

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"✅ Superuser yaratildi: {username}")
else:
    print(f"ℹ️  Superuser mavjud: {username}")
EOF

echo "🚀 Gunicorn ishga tushmoqda..."
exec gunicorn config.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile -