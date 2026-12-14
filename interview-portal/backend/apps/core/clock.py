"""Single source of 'now' so tests can control time."""
from datetime import datetime

from django.utils import timezone


def now() -> datetime:
    return timezone.now()
