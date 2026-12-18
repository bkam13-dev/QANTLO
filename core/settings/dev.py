from .base import *


DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

REST_AUTH['JWT_AUTH_SECURE'] = not DEBUG 


ALLOWED_HOSTS = ['localhost', '127.0.0.1']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}