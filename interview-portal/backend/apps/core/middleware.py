from __future__ import annotations

import uuid

from .context import RequestContext, reset_context, set_context
from .http import get_client_ip


class RequestContextMiddleware:
    """Assigns a request id, exposes it as X-Request-ID and stores request context."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex
        token = set_context(
            RequestContext(request_id=request_id, ip=get_client_ip(request), source="web")
        )
        try:
            response = self.get_response(request)
        finally:
            reset_context(token)
        response["X-Request-ID"] = request_id
        return response
