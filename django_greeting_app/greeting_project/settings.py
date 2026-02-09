# В INSTALLED_APPS добавьте 'greeting_app'
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'greeting_app',  # ← ДОБАВЬТЕ ЭТУ СТРОЧКУ
]

# В конец файла добавьте:
STATIC_URL = 'static/'