from __future__ import annotations

from django.core.serializers.json import DjangoJSONEncoder
from django.db import models

from apps.core import clock
from apps.core.models import Organization
from apps.core.uuid7 import uuid7


class ImmutableRecordError(RuntimeError):
    """Raised on any attempt to change or delete an audit row."""


class AppendOnlyQuerySet(models.QuerySet):
    def update(self, **kwargs):
        raise ImmutableRecordError("Audit records are append-only.")

    def delete(self):
        raise ImmutableRecordError("Audit records are append-only.")

    def bulk_update(self, *args, **kwargs):
        raise ImmutableRecordError("Audit records are append-only.")


class AuditLog(models.Model):
    """Append-only. In production also revoke UPDATE/DELETE on this table for the app DB role."""

    id = models.UUIDField(primary_key=True, default=uuid7, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="+")
    occurred_at = models.DateTimeField(default=clock.now, db_index=True)
    actor_id = models.UUIDField(null=True, blank=True)  # no FK: history outlives users
    actor_label = models.CharField(max_length=254, blank=True)
    actor_role = models.CharField(max_length=200, blank=True)
    actor_type = models.CharField(max_length=16, default="system")
    action = models.CharField(max_length=100)
    entity_type = models.CharField(max_length=60)
    entity_id = models.CharField(max_length=64)
    before = models.JSONField(null=True, blank=True, encoder=DjangoJSONEncoder)
    after = models.JSONField(null=True, blank=True, encoder=DjangoJSONEncoder)
    reason = models.TextField(blank=True)
    source = models.CharField(max_length=16, default="system")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    request_id = models.CharField(max_length=64, blank=True)

    objects = AppendOnlyQuerySet.as_manager()

    class Meta:
        indexes = [
            models.Index(fields=["organization", "entity_type", "entity_id", "occurred_at"]),
            models.Index(fields=["organization", "actor_id", "occurred_at"]),
            models.Index(fields=["organization", "action", "occurred_at"]),
        ]

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise ImmutableRecordError("Audit records are append-only.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ImmutableRecordError("Audit records are append-only.")
