from __future__ import annotations

from django.conf import settings
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.accounts.serializers import LoginSerializer, MeSerializer
from apps.accounts.services import auth as auth_service
from apps.accounts.services import tokens
from apps.core.http import get_client_ip
from apps.rbac.services import get_authz

XHR_HEADER = "X-Requested-With"
XHR_VALUE = "fetch"


def _meta(request) -> tokens.ClientMeta:
    return tokens.ClientMeta(
        ip=get_client_ip(request), user_agent=request.META.get("HTTP_USER_AGENT", "")
    )


def _require_xhr(request) -> None:
    """CSRF defence for cookie-authenticated endpoints: browsers cannot send this header cross-site."""
    if request.headers.get(XHR_HEADER) != XHR_VALUE:
        raise PermissionDenied("Missing required request header.")


def _session_response(user, session: tokens.IssuedSession) -> Response:
    authz = get_authz(user)
    response = Response(
        {
            "access_token": session.access_token,
            "token_type": "Bearer",
            "expires_in": session.expires_in,
            "user": MeSerializer(user).data,
            "roles": sorted(authz.roles),
            "permissions": sorted(authz.permissions),
        }
    )
    response.set_cookie(
        settings.REFRESH_COOKIE_NAME,
        session.refresh_token,
        max_age=settings.JWT_REFRESH_TTL_DAYS * 86400,
        httponly=True,
        secure=settings.REFRESH_COOKIE_SECURE,
        samesite="Strict",
        path=settings.REFRESH_COOKIE_PATH,
    )
    return response


def _clear_cookie(response: Response) -> Response:
    response.delete_cookie(settings.REFRESH_COOKIE_NAME, path=settings.REFRESH_COOKIE_PATH)
    return response


class LoginView(APIView):
    authentication_classes: list = []
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "login"

    def post(self, request):
        data = LoginSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        user, session = auth_service.login(
            data.validated_data["email"], data.validated_data["password"], _meta(request)
        )
        return _session_response(user, session)


class RefreshView(APIView):
    authentication_classes: list = []
    permission_classes = [AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "refresh"

    def post(self, request):
        _require_xhr(request)
        raw = request.COOKIES.get(settings.REFRESH_COOKIE_NAME)
        if not raw:
            raise tokens.InvalidRefreshToken()
        user, session = tokens.refresh_session(raw, _meta(request))
        return _session_response(user, session)


class LogoutView(APIView):
    authentication_classes: list = []
    permission_classes = [AllowAny]

    def post(self, request):
        _require_xhr(request)
        raw = request.COOKIES.get(settings.REFRESH_COOKIE_NAME)
        if raw:
            auth_service.logout(raw)
        return _clear_cookie(Response(status=status.HTTP_204_NO_CONTENT))


class LogoutAllView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        auth_service.logout_all(request.user)
        return _clear_cookie(Response(status=status.HTTP_204_NO_CONTENT))


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        authz = get_authz(request.user)
        return Response(
            {
                "user": MeSerializer(request.user).data,
                "roles": sorted(authz.roles),
                "permissions": sorted(authz.permissions),
            }
        )

    def patch(self, request):
        serializer = MeSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
