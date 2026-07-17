from config.settings.base import *

# Production settings
DEBUG = False

# Ensure ALLOWED_HOSTS is defined and not empty
if not ALLOWED_HOSTS:
    raise ImproperlyConfigured(
        "ALLOWED_HOSTS must be defined in production environment."
    )

# Database
# Production MUST configure an external database via DATABASE_URL
DATABASES = {"default": env.db("DATABASE_URL")}

# HTTPS and security configs
SECURE_SSL_REDIRECT = env.bool("SECURE_SSL_REDIRECT", default=True)
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_CONTENT_TYPE_NOSNIFF = True
