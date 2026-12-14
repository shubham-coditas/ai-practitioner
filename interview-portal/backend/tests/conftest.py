import pytest
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.core.models import Organization
from apps.rbac.models import Role, UserRole
from apps.rbac.seed import seed_permissions, seed_roles

PASSWORD = "correct-horse-battery"


@pytest.fixture
def org(db) -> Organization:
    seed_permissions()
    organization = Organization.objects.create(name="Test Org", slug="default")
    seed_roles(organization)
    return organization


@pytest.fixture
def make_user(org):
    def _make(email="user@example.com", role="scheduler", password=PASSWORD) -> User:
        user = User.objects.create_user(email, password, organization=org, full_name="Test User")
        UserRole.objects.create(user=user, role=Role.objects.get(organization=org, key=role))
        return user

    return _make


@pytest.fixture
def api() -> APIClient:
    return APIClient()
