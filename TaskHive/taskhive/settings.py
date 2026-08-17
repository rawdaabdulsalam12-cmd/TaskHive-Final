"""
Django settings for the TaskHive project.
"""

import os
from dotenv import load_dotenv
load_dotenv()
from pathlib import Path

# BASE_DIR = the root folder of the project (where manage.py lives)
BASE_DIR = Path(__file__).resolve().parent.parent

# -------------------------------------------------------------------
# SECURITY
# -------------------------------------------------------------------
# In a real production app this key must be secret and read from an
# environment variable. For a student/graduation project this is fine.
SECRET_KEY = 'django-insecure-change-this-key-before-you-deploy-anywhere'

# Keep DEBUG = True while developing/presenting locally so you can see
# full error pages if something breaks. Set to False in production.
DEBUG = True

ALLOWED_HOSTS = ['*']  # For local presentation only. Restrict in production.

# -------------------------------------------------------------------
# APPLICATIONS
# -------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'tasks',  # our own app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'taskhive.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # DIRS is empty because each app keeps its templates inside
        # tasks/templates/. APP_DIRS=True makes Django look there.
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'taskhive.wsgi.application'

# -------------------------------------------------------------------
# DATABASE  (PostgreSQL, as required by the assignment)
# -------------------------------------------------------------------
# Update these 5 values to match the PostgreSQL database you created
# locally (the same way you did it in the lab).
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'asmaa_db',
        'USER': 'postgres',
        'PASSWORD':os.environ.get('DB_PASSWORD'),
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# -------------------------------------------------------------------
# PASSWORD VALIDATION
# -------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# -------------------------------------------------------------------
# INTERNATIONALIZATION
# -------------------------------------------------------------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Cairo'
USE_I18N = True
USE_TZ = True

# -------------------------------------------------------------------
# STATIC FILES (CSS)
# -------------------------------------------------------------------
STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# -------------------------------------------------------------------
# LOGIN / LOGOUT REDIRECTS
# -------------------------------------------------------------------
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'

# -------------------------------------------------------------------
# OPTIONAL AI FEATURE (Part 5 - "The AI Twist")
# -------------------------------------------------------------------
# Put your real OpenAI key here (or set it as an environment variable
# called OPENAI_API_KEY) ONLY if you want the live AI risk-assessment
# feature to work. If you leave this empty, the app still works fine -
# it will just show a friendly placeholder message instead of a real
# AI-generated risk assessment.
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
