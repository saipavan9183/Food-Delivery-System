import os

from app.core import config


def test_database_url_is_configured_for_local_development():
    assert config.DATABASE_URL is not None
    assert 'sqlite' in config.DATABASE_URL or 'postgresql' in config.DATABASE_URL
