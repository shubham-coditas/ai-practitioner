"""Uniform error envelope: {"error": {"code", "message", "details", "request_id"}}."""
from __future__ import annotations

import logging
from collections.abc import Iterator
from typing import Any

from django.core.exceptions import PermissionDenied as DjangoPermissionDenied
from django.http import Http404
from rest_framework import exceptions as drf
from rest_framework.response import Response
from rest_framework.views import set_rollback

from .context import get_context

logger = logging.getLogger(__name__)


class DomainError(drf.APIException):
    """Business-rule failure. Subclass and set status_code/default_code/default_detail."""

    status_code = 422
    default_code = "business_rule_violation"
    default_detail = "The request violates a business rule."
    keep_transaction = False  # True keeps writes made before raising (e.g. failed-login counters)

    def __init__(self, detail: str | None = None, code: str | None = None, *, details=None):
        super().__init__(detail=detail, code=code)
        self.details = details or []


class Conflict(DomainError):
    status_code = 409
    default_code = "conflict"
    default_detail = "The request conflicts with the current state."


def _flatten(detail: Any, prefix: str = "") -> Iterator[dict[str, str]]:
    if isinstance(detail, dict):
        for key, value in detail.items():
            yield from _flatten(value, f"{prefix}.{key}" if prefix else str(key))
    elif isinstance(detail, list):
        for item in detail:
            if isinstance(item, dict | list):
                yield from _flatten(item, prefix)
            else:
                yield {"field": prefix, "issue": str(item)}
    else:
        yield {"field": prefix, "issue": str(detail)}


def _envelope(code: str, message: str, details: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "error": {
            "code": code,
            "message": message,
            "details": details,
            "request_id": get_context().request_id,
        }
    }


def api_exception_handler(exc: Exception, context: dict[str, Any]) -> Response:
    if isinstance(exc, Http404):
        exc = drf.NotFound()
    elif isinstance(exc, DjangoPermissionDenied):
        exc = drf.PermissionDenied()

    if not isinstance(exc, drf.APIException):
        logger.exception("Unhandled exception")
        set_rollback()
        return Response(_envelope("INTERNAL_ERROR", "An unexpected error occurred.", []), status=500)

    headers: dict[str, str] = {}
    if getattr(exc, "auth_header", None):
        headers["WWW-Authenticate"] = exc.auth_header
    if getattr(exc, "wait", None):
        headers["Retry-After"] = str(int(exc.wait))

    if isinstance(exc, drf.ValidationError):
        code, message = "VALIDATION_ERROR", "Request validation failed."
        details = list(_flatten(exc.detail))
    else:
        code = str(exc.get_codes()).upper()
        message = str(exc.detail)
        details = list(getattr(exc, "details", []))

    if not getattr(exc, "keep_transaction", False):
        set_rollback()
    return Response(_envelope(code, message, details), status=exc.status_code, headers=headers)
