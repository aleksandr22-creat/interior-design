import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'interior.settings')
django.setup()

from django.contrib.auth.models import User
from orders.models import Category

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin12345')
    print('Администратор admin / admin12345 создан')
else:
    print('Администратор admin уже существует')

for name in ['Квартира', 'Частный дом', 'Офис', 'Кафе / ресторан']:
    category, created = Category.objects.get_or_create(name=name)
    if created:
        print('Добавлена категория:', name)
