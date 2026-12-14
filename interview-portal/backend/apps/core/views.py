from django.core.cache import cache
from django.db import connection
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView


class LiveView(APIView):
    authentication_classes: list = []
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"status": "ok"})


class ReadyView(APIView):
    authentication_classes: list = []
    permission_classes = [AllowAny]

    def get(self, request):
        try:
            connection.ensure_connection()
            cache.set("health", "ok", 5)
            healthy = cache.get("health") == "ok"
        except Exception:  # noqa: BLE001 - any dependency failure means not ready
            healthy = False
        return Response({"status": "ok" if healthy else "unavailable"}, status=200 if healthy else 503)
