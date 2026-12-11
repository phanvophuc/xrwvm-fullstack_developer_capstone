from .settings import *
import os

DEBUG = False

SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "DJANGO_ALLOWED_HOSTS",
        "localhost,127.0.0.1"
    ).split(",")
    if host.strip()
]

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get(
        "DJANGO_CSRF_TRUSTED_ORIGINS", ""
    ).split(",")
    if origin.strip()
]

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO", "https"
)

SESSION_COOKIE_SECURE = (
    os.environ.get("DJANGO_SECURE_COOKIES", "1") == "1"
)

CSRF_COOKIE_SECURE = SESSION_COOKIE_SECURE

MIDDLEWARE = list(MIDDLEWARE)

MIDDLEWARE.insert(
    MIDDLEWARE.index(
        "django.middleware.security.SecurityMiddleware"
    ) + 1,
    "whitenoise.middleware.WhiteNoiseMiddleware"
)

DATABASES["default"]["NAME"] = (
    "/tmp/capstone.sqlite3"
)

STORAGES = {
    "default": {
        "BACKEND":
        "django.core.files.storage.FileSystemStorage"
    },
    "staticfiles": {
        "BACKEND":
        "whitenoise.storage.CompressedStaticFilesStorage"
    },
}
