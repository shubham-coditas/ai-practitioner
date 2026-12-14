"""Access (JWT) and refresh (opaque, rotating) token handling."""
from __future__ import annotations

import hashlib
import secrets
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

import jwt
from django.conf import settings
from rest_framework import exceptions as drf

from apps.accounts.models import RefreshToken, User, UserStatus
from apps.audit import services as audit
from apps.core import clock
from apps.core.exceptions import DomainError


class TokenExpired(drf.AuthenticationFailed):
    default_code = "token_expired"
    default_detail = "The access token has expired."


class InvalidAccessToken(drf.AuthenticationFailed):
    default_code = "invalid_token"
    default_detail = "The access token is invalid."


class InvalidRefreshToken(DomainError):
    status_code = 401
    default_code = "invalid_token"
    default_detail = "The refresh token is invalid or expired."
    keep_transaction = True


class TokenReuseDetected(InvalidRefreshToken):
    default_code = "token_reused"
    default_detail = "The refresh token was already used. Please sign in again."


@dataclass(frozen=True)
class ClientMeta:
    ip: str | None
    user_agent: str


@dataclass(frozen=True)
class IssuedSession:
    access_token: str
    expires_in: int
    refresh_token: str
    refresh_expires_at: datetime


def hash_token(raw: str) -> str:
    return hashlib.sha256(raw.encode()).hexdigest()


def issue_access_token(user: User) -> tuple[str, int]:
    now = clock.now()
    ttl = settings.JWT_ACCESS_TTL_SECONDS
    payload = {
        "iss": settings.JWT_ISSUER,
        "sub": str(user.id),
        "org": str(user.organization_id),
        "iat": int(now.timestamp()),
        "exp": int(now.timestamp()) + ttl,
        "jti": uuid.uuid4().hex,
        "scope": "staff",
    }
    token = jwt.encode(
        payload,
        settings.JWT_KEYS[settings.JWT_ACTIVE_KID],
        algorithm="HS256",
        headers={"kid": settings.JWT_ACTIVE_KID},
    )
    return token, ttl


def decode_access_token(token: str) -> dict[str, Any]:
    try:
        kid = jwt.get_unverified_header(token).get("kid")
        key = settings.JWT_KEYS.get(kid)
        if key is None:
            raise InvalidAccessToken()
        return jwt.decode(
            token,
            key,
            algorithms=["HS256"],
            issuer=settings.JWT_ISSUER,
            leeway=60,
            options={"require": ["exp", "iat", "sub", "scope"]},
        )
    except jwt.ExpiredSignatureError as exc:
        raise TokenExpired() from exc
    except jwt.PyJWTError as exc:
        raise InvalidAccessToken() from exc


def _new_refresh(user: User, meta: ClientMeta, family_id: uuid.UUID) -> tuple[str, RefreshToken]:
    raw = secrets.token_urlsafe(32)
    row = RefreshToken.objects.create(
        user=user,
        family_id=family_id,
        token_hash=hash_token(raw),
        ip_address=meta.ip,
        user_agent=meta.user_agent[:255],
        expires_at=clock.now() + timedelta(days=settings.JWT_REFRESH_TTL_DAYS),
    )
    return raw, row


def issue_session(user: User, meta: ClientMeta, family_id: uuid.UUID | None = None) -> IssuedSession:
    access, ttl = issue_access_token(user)
    raw, row = _new_refresh(user, meta, family_id or uuid.uuid4())
    return IssuedSession(access, ttl, raw, row.expires_at)


def revoke_family(family_id: uuid.UUID) -> None:
    RefreshToken.objects.filter(family_id=family_id, revoked_at__isnull=True).update(
        revoked_at=clock.now()
    )


def revoke_all_for_user(user: User) -> None:
    RefreshToken.objects.filter(user=user, revoked_at__isnull=True).update(revoked_at=clock.now())


def refresh_session(raw: str, meta: ClientMeta) -> tuple[User, IssuedSession]:
    """Rotate a refresh token. Runs inside the request transaction (ATOMIC_REQUESTS)."""
    token = (
        RefreshToken.objects.select_for_update()
        .select_related("user__organization")
        .filter(token_hash=hash_token(raw))
        .first()
    )
    now = clock.now()
    if token is None or token.revoked_at or token.expires_at <= now:
        raise InvalidRefreshToken()
    user = token.user
    if user.status != UserStatus.ACTIVE:
        raise InvalidRefreshToken()

    if token.rotated_at is not None:
        if (now - token.rotated_at).total_seconds() <= settings.REFRESH_GRACE_SECONDS:
            return user, issue_session(user, meta, token.family_id)  # parallel tab, still safe
        revoke_family(token.family_id)
        audit.record(
            action="auth.refresh.reuse_detected",
            entity_type="user",
            entity_id=user.id,
            organization=user.organization,
            reason="Refresh token reuse; session family revoked.",
        )
        raise TokenReuseDetected()

    session = issue_session(user, meta, token.family_id)
    new_row = RefreshToken.objects.get(token_hash=hash_token(session.refresh_token))
    token.rotated_at = now
    token.replaced_by = new_row
    token.save(update_fields=["rotated_at", "replaced_by", "updated_at"])
    return user, session
