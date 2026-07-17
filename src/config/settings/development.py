from config.settings.base import *

# Development specific settings
DEBUG = env.bool("DEBUG", default=True)

# Database
# Default is SQLite database located in BASE_DIR (src/)
DATABASES = {
    "default": env.db("DATABASE_URL", default=f"sqlite:///{BASE_DIR}/db.sqlite3")
}

# Email backend for development
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
