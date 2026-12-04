
"""
Django settings for banking_system project.
"""

from pathlib import Path
import os
import dj_database_url

# Build paths
BASE_DIR = Path(__file__).resolve(strict=True).parent.parent

# Load backend/.env
_env_file = BASE_DIR / '.env'
if _env_file.exists():
    for _line in _env_file.read_text(encoding='utf-8').splitlines():
        _line = _line.strip()
        if _line and not _line.startswith('#') and '=' in _line:
            _k, _v = _line.split('=', 1)
            os.environ.setdefault(
                _k.strip(),
                _v.strip().strip('"').strip("'")
            )

# Debug configuration
DEBUG = os.environ.get('DEBUG', 'True').lower() == 'true'

# Secret key
SECRET_KEY = os.environ.get('SECRET_KEY', '')

if not DEBUG and (
    len(SECRET_KEY) < 32 or 'change-me' in SECRET_KEY
):
    from django.core.exceptions import ImproperlyConfigured
    raise ImproperlyConfigured(
        'Set a strong, unique SECRET_KEY (32+ characters) '
        'in the environment when DEBUG=False.'
    )

SECRET_KEY = SECRET_KEY or 'dev-only-change-me-in-production'

# Allowed hosts
ALLOWED_HOSTS = os.environ.get(
    'ALLOWED_HOSTS',
    '127.0.0.1,localhost,.vercel.app'
).split(',')

CSRF_TRUSTED_ORIGINS = [
    'https://*.vercel.app',
]

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

# Cache configuration
_redis_cache = os.environ.get('REDIS_CACHE_URL', '')

CACHES = {
    'default': (
        {
            'BACKEND': 'django.core.cache.backends.redis.RedisCache',
            'LOCATION': _redis_cache
        }
        if _redis_cache else {
            'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'
        }
    )
}

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'django_celery_beat',

    'accounts',
    'core',
    'transactions',
    'ai_assistant',
    'services',
    'api',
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

ROOT_URLCONF = 'banking_system.urls'
AUTH_USER_MODEL = 'accounts.User'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

WSGI_APPLICATION = 'banking_system.wsgi.application'

# Database Configuration
# Neon PostgreSQL on Vercel, SQLite for local development

DATABASE_URL = os.environ.get('DATABASE_URL')

if DATABASE_URL:
    DATABASES = {
        'default': dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
            conn_health_checks=True,
            ssl_require=True,
        )
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Banking configuration
ACCOUNT_NUMBER_START_FROM = 1000000000
MINIMUM_DEPOSIT_AMOUNT = 10
MINIMUM_WITHDRAWAL_AMOUNT = 10

# Login redirect
LOGIN_REDIRECT_URL = 'home'

# Celery settings
CELERY_BROKER_URL = 'redis://localhost:6379'
CELERY_RESULT_BACKEND = 'redis://localhost:6379'
CELERY_ACCEPT_CONTENT = ['application/json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = TIME_ZONE

# REST API
API_TOKEN_MAX_AGE = 60 * 60 * 24 * 7
FRONTEND_DIR = BASE_DIR.parent / 'frontend'

# India banking configuration
BANK_NAME = 'SecureBank'
BANK_IFSC = 'SECB0000001'

# AI assistant
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', '')
ANTHROPIC_MODEL = os.environ.get(
    'ANTHROPIC_MODEL',
    'claude-sonnet-5-5'
)

# WhatsApp Business Cloud API
WHATSAPP_VERIFY_TOKEN = os.environ.get(
    'WHATSAPP_VERIFY_TOKEN',
    'securebank-verify'
)
WHATSAPP_TOKEN = os.environ.get('WHATSAPP_TOKEN', '')
WHATSAPP_PHONE_ID = os.environ.get('WHATSAPP_PHONE_ID', '')
WHATSAPP_APP_SECRET = os.environ.get('WHATSAPP_APP_SECRET', '')

# SMS configuration
MSG91_AUTHKEY = os.environ.get('MSG91_AUTHKEY', '')
SMS_PROVIDER = os.environ.get('SMS_PROVIDER', '').lower()
MSG91_TEMPLATE_ID = os.environ.get('MSG91_TEMPLATE_ID', '')
FAST2SMS_KEY = os.environ.get('FAST2SMS_KEY', '')
TWILIO_SID = os.environ.get('TWILIO_SID', '')
TWILIO_TOKEN = os.environ.get('TWILIO_TOKEN', '')
TWILIO_FROM = os.environ.get('TWILIO_FROM', '')

# OTP configuration
OTP_DEV_MODE = (not SMS_PROVIDER) and DEBUG
LOGIN_OTP = os.environ.get('LOGIN_OTP', 'True') == 'True'
HIGH_VALUE_TRANSFER = 10000

# KYC document uploads
KYC_DOC_DIR = BASE_DIR / 'private_media' / 'kyc'
KYC_MAX_BYTES = 2 * 1024 * 1024
KYC_REQUIRE_REVIEW = (
    os.environ.get('KYC_REQUIRE_REVIEW', 'True') == 'True'
)
