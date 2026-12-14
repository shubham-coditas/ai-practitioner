"""Idempotent seeding. System roles are synced to the catalogue; custom roles are never touched."""
from __future__ import annotations

from django.db import transaction

from apps.core.models import Organization

from .catalog import PERMISSIONS, SYSTEM_ROLES
from .models import Permission, Role, RolePermission


def seed_permissions() -> None:
    for key, description in PERMISSIONS.items():
        resource, _, action = key.partition(".")
        Permission.objects.update_or_create(
            key=key, defaults={"resource": resource, "action": action, "description": description}
        )
    Permission.objects.exclude(key__in=PERMISSIONS).delete()


@transaction.atomic
def seed_roles(organization: Organization) -> None:
    for key, (name, description, permissions, mfa_required) in SYSTEM_ROLES.items():
        role, _ = Role.objects.update_or_create(
            organization=organization,
            key=key,
            defaults={
                "name": name,
                "description": description,
                "is_system": True,
                "mfa_required": mfa_required,
            },
        )
        existing = set(role.role_permissions.values_list("permission_id", flat=True))
        RolePermission.objects.bulk_create(
            [RolePermission(role=role, permission_id=p) for p in permissions - existing]
        )
        role.role_permissions.exclude(permission_id__in=permissions).delete()
