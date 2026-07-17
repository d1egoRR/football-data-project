from django.conf import settings
from django.contrib.auth.models import User


def test_django_settings_loaded():
    """Verify that Django settings are loaded and base configuration is accessible."""
    assert settings.SECRET_KEY is not None
    # Note: pytest-django automatically overrides settings.DEBUG to False during tests
    # to match Django's standard testing behavior.
    assert isinstance(settings.DEBUG, bool)


def test_database_connectivity():
    """Verify that database is connected and queries can be executed on built-in models.

    This test verifies that database migrations were applied and the SQLite
    connection is fully functional.
    """
    user_count = User.objects.count()
    assert isinstance(user_count, int)
    assert user_count == 0
