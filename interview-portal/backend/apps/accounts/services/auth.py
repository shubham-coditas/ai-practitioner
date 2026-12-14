"""Staff login with lockout. Failure counters persist (InvalidCredentials keeps the transaction)."""
from __future__ import annotations

from datetime import timedelta
from functools import lru_cache

from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password

from apps.accounts.models import RefreshToken, User, UserStatus
from apps.accounts.services.tokens import (
    ClientMeta,
    IssuedSession,
    hash_token,
    issue_session,
    revoke_all_for_user,
    revoke_family,
)
from apps.audit import services as audit
from apps.core import clock
from apps.core.exceptions import DomainError


class InvalidCredentials(DomainError):
    status_code = 401
    default_code = "invalid_credentials"
    default_detail = "Invalid email or password."
    keep_transaction = True  # persist failed-attempt counters even though the response is an error


@lru_cache(maxsize=1)
def _dummy_hash() -> str:
    return make_password("dummy-password-for-constant-time")


def _register_failure(user: User) -> None:
    user.failed_login_count += 1
    locked = user.failed_login_count >= settings.LOGIN_MAX_FAILED_ATTEMPTS
    if locked:
        user.locked_until = clock.now() + timedelta(minutes=settings.LOGIN_LOCKOUT_MINUTES)
        user.failed_login_count = 0
    user.save(update_fields=["failed_login_count", "locked_until", "updated_at"])
    audit.record(
        action="auth.account.locked" if locked else "auth.login.failed",
        entity_type="user",
        entity_id=user.id,
        organization=user.organization,
    )


def login(email: str, password: str, meta: ClientMeta) -> tuple[User, IssuedSession]:
    email = email.strip().lower()
    user = (
        User.objects.select_related("organization")
        .filter(organization__slug=settings.DEFAULT_ORG_SLUG, email=email)
        .first()
    )
    # Always verify a hash so unknown and known emails take similar time.
    password_ok = check_password(password, user.password if user else _dummy_hash())
    locked = bool(user and user.locked_until and user.locked_until > clock.now())

    if user is None or not password_ok or locked or user.status != UserStatus.ACTIVE:
        if user is not None and not locked:
            _register_failure(user)
        raise InvalidCredentials()

    user.failed_login_count = 0
    user.locked_until = None
    user.last_login = clock.now()
    user.save(update_fields=["failed_login_count", "locked_until", "last_login", "updated_at"])
    audit.record(
        action="auth.login.success",
        entity_type="user",
        entity_id=user.id,
        organization=user.organization,
        actor=user,
    )
    return user, issue_session(user, meta)


def logout(raw_refresh_token: str) -> None:
    token = RefreshToken.objects.filter(token_hash=hash_token(raw_refresh_token)).first()
    if token is not None:
        revoke_family(token.family_id)


def logout_all(user: User) -> None:
    revoke_all_for_user(user)
