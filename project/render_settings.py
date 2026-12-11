from .settings import *

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'notes',
]

ALLOWED_HOSTS = ['django-notes-management-system-1.onrender.com']

ROOT_URLCONF = 'project.render_urls'
