"""Effective roles and permissions per user, cached briefly."""
from __future__ import annotations

from dataclasses import dataclass

from django.core.cache import cache

from .models import Permission, Role

CACHE_TTL_SECONDS = 300


@dataclass(frozen=True)
class Authz:
    roles: frozenset[str]
    permissions: frozenset[str]


def _key(user_id: object) -> str:
    return f"rbac:authz:{user_id}"


def get_authz(user) -> Authz:
    cached = cache.get(_key(user.id))
    if cached is not None:
        return Authz(frozenset(cached["roles"]), frozenset(cached["permissions"]))
    roles = set(Role.objects.filter(user_roles__user=user).values_list("key", flat=True))
    permissions = set(
        Permission.objects.filter(role_permissions__role__user_roles__user=user).values_list(
            "key", flat=True
        )
    )
    cache.set(_key(user.id), {"roles": sorted(roles), "permissions": sorted(permissions)}, CACHE_TTL_SECONDS)
    return Authz(frozenset(roles), frozenset(permissions))


def invalidate_authz(*user_ids: object) -> None:
    cache.delete_many([_key(user_id) for user_id in user_ids])


def user_requires_mfa(user) -> bool:
    return Role.objects.filter(user_roles__user=user, mfa_required=True).exists()
