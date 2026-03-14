from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import VaultSecret
from .serializers import VaultSecretSerializer, VaultSecretCreateSerializer

class VaultSecretViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can ONLY see their own secrets
        return VaultSecret.objects.filter(owner=self.request.user)

    def get_serializer_class(self):
        if self.action == 'create':
            return VaultSecretCreateSerializer
        return VaultSecretSerializer

    def perform_create(self, serializer):
        serializer.save()

    @action(detail=True, methods=['get'])
    def reveal(self, request, pk=None):
        """Decrypt and return the secret value."""
        secret = self.get_object()
        return Response({'value': secret.get_value()})