from __future__ import annotations

from django.conf import settings
from django.db import models

from apps.core import clock
from apps.core.models import OrgScopedModel, TimeStampedModel


class Permission(models.Model):
    """Code-owned catalogue entry (apps/rbac/catalog.py), synced after migrate."""

    key = models.CharField(max_length=80, primary_key=True)
    resource = models.CharField(max_length=40)
    action = models.CharField(max_length=40)
    description = models.CharField(max_length=200)

    def __str__(self) -> str:
        return self.key


class Role(OrgScopedModel):
    key = models.SlugField(max_length=60)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=300, blank=True)
    is_system = models.BooleanField(default=False)
    mfa_required = models.BooleanField(default=False)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "key"], name="uniq_role_org_key")]

    def __str__(self) -> str:
        return self.key


class RolePermission(TimeStampedModel):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="role_permissions")
    permission = models.ForeignKey(
        Permission, on_delete=models.CASCADE, related_name="role_permissions"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["role", "permission"], name="uniq_role_permission")
        ]


class UserRole(TimeStampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="user_roles")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="user_roles")
    granted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+"
    )
    granted_at = models.DateTimeField(default=clock.now)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "role"], name="uniq_user_role")]
