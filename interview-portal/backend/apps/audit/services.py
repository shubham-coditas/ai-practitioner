"""Audit writer. Call inside the business transaction so a failed audit rolls the change back."""
from __future__ import annotations

from typing import Any

from apps.core.context import get_context
from apps.core.models import Organization

from .models import AuditLog

_SENSITIVE = ("password", "token", "secret", "hash", "otp", "recovery")


def sanitize(value: Any) -> Any:
    """Strip secrets before they reach the audit trail."""
    if isinstance(value, dict):
        return {
            key: "[redacted]" if any(s in str(key).lower() for s in _SENSITIVE) else sanitize(item)
            for key, item in value.items()
        }
    if isinstance(value, list | tuple):
        return [sanitize(item) for item in value]
    return value


def record(
    *,
    action: str,
    entity_type: str,
    entity_id: object,
    organization: Organization,
    actor: Any = None,
    before: Any = None,
    after: Any = None,
    reason: str = "",
) -> AuditLog:
    ctx = get_context()
    return AuditLog.objects.create(
        organization=organization,
        actor_id=getattr(actor, "id", None) or ctx.actor_id,
        actor_label=getattr(actor, "email", "") or ctx.actor_label,
        actor_role=ctx.actor_role,
        actor_type="user" if actor is not None else ctx.actor_type,
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id),
        before=sanitize(before),
        after=sanitize(after),
        reason=reason,
        source=ctx.source,
        ip_address=ctx.ip,
        request_id=ctx.request_id,
    )
