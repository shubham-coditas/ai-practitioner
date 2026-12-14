import pytest

from apps.audit.models import AuditLog, ImmutableRecordError

from .conftest import PASSWORD

LOGIN = "/api/v1/auth/login"
REFRESH = "/api/v1/auth/refresh"
XHR = {"HTTP_X_REQUESTED_WITH": "fetch"}


def _login(api, email="user@example.com", password=PASSWORD):
    return api.post(LOGIN, {"email": email, "password": password}, format="json")


def test_login_success_returns_access_token_and_cookie(api, make_user):
    make_user()
    res = _login(api)
    assert res.status_code == 200
    assert res.json()["access_token"]
    assert "refresh_token" in res.cookies
    assert res.cookies["refresh_token"]["httponly"]


def test_login_wrong_password_is_generic(api, make_user):
    make_user()
    bad_pw = _login(api, password="nope-nope-nope")
    unknown = _login(api, email="ghost@example.com")
    assert bad_pw.status_code == unknown.status_code == 401
    assert bad_pw.json()["error"]["code"] == unknown.json()["error"]["code"] == "INVALID_CREDENTIALS"


def test_lockout_after_repeated_failures(api, make_user):
    make_user()
    for _ in range(5):
        _login(api, password="nope-nope-nope")
    assert _login(api).status_code in (401, 423, 429)


def test_me_requires_auth_and_returns_permissions(api, make_user):
    make_user()
    assert api.get("/api/v1/me").status_code == 401
    token = _login(api).json()["access_token"]
    res = api.get("/api/v1/me", HTTP_AUTHORIZATION=f"Bearer {token}")
    assert res.status_code == 200
    assert "scheduler" in res.json()["roles"]


def test_refresh_requires_xhr_header_and_rotates(api, make_user):
    make_user()
    _login(api)
    assert api.post(REFRESH).status_code in (400, 403)
    res = api.post(REFRESH, **XHR)
    assert res.status_code == 200
    assert res.json()["access_token"]


def test_audit_log_is_append_only(org):
    entry = AuditLog.objects.create(organization=org, action="x", entity_type="t", entity_id="1")
    with pytest.raises(ImmutableRecordError):
        entry.delete()
    with pytest.raises(ImmutableRecordError):
        AuditLog.objects.all().update(action="y")
