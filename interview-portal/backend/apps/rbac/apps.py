from django.apps import AppConfig
from django.db.models.signals import post_migrate


def _seed_permissions(sender, **kwargs) -> None:
    from .seed import seed_permissions

    seed_permissions()


class RbacConfig(AppConfig):
    name = "apps.rbac"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self) -> None:
        post_migrate.connect(_seed_permissions, sender=self)
