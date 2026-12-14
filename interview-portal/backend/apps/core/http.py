from __future__ import annotations

from django.conf import settings


def get_client_ip(request) -> str | None:
    """Client IP. X-Forwarded-For is only trusted when behind our own proxy."""
    if settings.TRUST_X_FORWARDED_FOR:
        forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
        if forwarded:
            return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")
