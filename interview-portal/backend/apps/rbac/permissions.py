"""DRF permission classes. Deny by default; every view must declare a policy."""
from __future__ import annotations

from rest_framework.permissions import BasePermission

from .services import get_authz


class DenyByDefault(BasePermission):
    message = "This endpoint has no explicit permission policy."

    def has_permission(self, request, view) -> bool:
        return False


class HasPermission(BasePermission):
    """Views declare `permission_map = {action_or_http_method: "permission.key"}`."""

    def has_permission(self, request, view) -> bool:
        user = request.user
        if not user or not user.is_authenticated:
            return False
        mapping = getattr(view, "permission_map", {})
        action = getattr(view, "action", None)
        required = mapping.get(action) if action in mapping else mapping.get(request.method)
        return required is not None and required in get_authz(user).permissions
