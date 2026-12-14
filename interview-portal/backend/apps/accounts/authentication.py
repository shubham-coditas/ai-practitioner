from __future__ import annotations

from rest_framework.authentication import BaseAuthentication, get_authorization_header
from rest_framework.exceptions import AuthenticationFailed

from apps.accounts.models import User, UserStatus
from apps.accounts.services import tokens
from apps.core.context import update_context
from apps.rbac.services import get_authz


class JWTAuthentication(BaseAuthentication):
    """Bearer access-token authentication for staff users."""

    def authenticate_header(self, request) -> str:
        return "Bearer"

    def authenticate(self, request):
        parts = get_authorization_header(request).split()
        if not parts or parts[0].lower() != b"bearer":
            return None
        if len(parts) != 2:
            raise AuthenticationFailed("Malformed Authorization header.")

        claims = tokens.decode_access_token(parts[1].decode())
        if claims.get("scope") != "staff":
            return None
        user = User.objects.select_related("organization").filter(pk=claims["sub"]).first()
        if user is None or user.status != UserStatus.ACTIVE:
            raise tokens.InvalidAccessToken()

        authz = get_authz(user)
        update_context(
            actor_id=str(user.id),
            actor_label=user.email,
            actor_role=",".join(sorted(authz.roles)),
            actor_type="user",
        )
        return user, claims
