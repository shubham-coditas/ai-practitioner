"""Create the organisation, seed roles and create the first Super Admin.

Usage: BOOTSTRAP_ADMIN_PASSWORD=... python manage.py bootstrap_org --name "Acme" --slug default \
        --admin-email admin@example.com --admin-name "Admin"
"""
from __future__ import annotations

import os
from getpass import getpass

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.accounts.models import User
from apps.core.models import Organization
from apps.rbac.models import Role, UserRole
from apps.rbac.seed import seed_permissions, seed_roles


class Command(BaseCommand):
    help = "Create the organisation, seed RBAC and create the first Super Admin (idempotent)."

    def add_arguments(self, parser):
        parser.add_argument("--name", required=True)
        parser.add_argument("--slug", default="default")
        parser.add_argument("--admin-email", required=True)
        parser.add_argument("--admin-name", required=True)

    @transaction.atomic
    def handle(self, *args, **opts):
        seed_permissions()
        org, _ = Organization.objects.get_or_create(slug=opts["slug"], defaults={"name": opts["name"]})
        seed_roles(org)
        email = opts["admin_email"].strip().lower()
        if User.objects.filter(organization=org, email=email).exists():
            self.stdout.write("Admin already exists; roles re-synced.")
            return
        password = os.environ.get("BOOTSTRAP_ADMIN_PASSWORD") or getpass("Admin password: ")
        if not password:
            raise CommandError("A password is required.")
        user = User.objects.create_user(
            email, password, organization=org, full_name=opts["admin_name"]
        )
        UserRole.objects.create(user=user, role=Role.objects.get(organization=org, key="super_admin"))
        self.stdout.write(self.style.SUCCESS(f"Created Super Admin {email} in {org.slug}."))
