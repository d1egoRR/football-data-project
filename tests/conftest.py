import os

import pytest

# Ensure the django settings module is set for pytest
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")


@pytest.fixture(autouse=True)
def enable_db_access_for_all_tests(db):
    """Automatically enable database access for all tests.

    This ensures that any test attempting database operations has access
    to the test database without requiring explicit django_db marks on
    every test function, complying with MVP simplicity.
    """
    pass
