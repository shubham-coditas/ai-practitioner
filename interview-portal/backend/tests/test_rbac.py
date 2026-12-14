from apps.rbac.catalog import PERMISSIONS, SYSTEM_ROLES
from apps.rbac.services import get_authz


def test_catalog_roles_only_reference_known_permissions():
    for key, (_, _, perms, _) in SYSTEM_ROLES.items():
        assert perms <= set(PERMISSIONS), key


def test_get_authz_reflects_role(make_user):
    gatekeeper = make_user("gate@example.com", role="gatekeeper")
    authz = get_authz(gatekeeper)
    assert "checkin.mark" in authz.permissions
    assert "user.manage" not in authz.permissions


def test_super_admin_has_everything(make_user):
    assert get_authz(make_user("root@example.com", role="super_admin")).permissions == set(PERMISSIONS)
