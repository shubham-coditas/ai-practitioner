"""Test settings: fast password hashing, in-memory cache. Requires a PostgreSQL test database."""
import os

os.environ.setdefault("DJANGO_SECRET_KEY", "test-only-secret-key-not-for-production-use")
os.environ.setdefault("JWT_SIGNING_KEY", "test-only-jwt-signing-key-not-for-production-use-0123456789")
os.environ.setdefault("POSTGRES_PASSWORD", "interview_portal")
os.environ.setdefault("DJANGO_DEBUG", "true")

from .base import *  # noqa: E402,F401,F403

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
REFRESH_COOKIE_SECURE = False
SECURE_SSL_REDIRECT = False
