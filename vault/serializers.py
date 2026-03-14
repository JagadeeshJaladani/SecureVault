from rest_framework import serializers
from .models import VaultSecret

class VaultSecretSerializer(serializers.ModelSerializer):
    class Meta:
        model  = VaultSecret
        fields = ['id', 'title', 'category', 'created_at', 'updated_at']
        # NOTE: encrypted_value is NEVER exposed in the API

class VaultSecretCreateSerializer(serializers.ModelSerializer):
    plaintext_value = serializers.CharField(write_only=True)

    class Meta:
        model  = VaultSecret
        fields = ['title', 'category', 'plaintext_value']

    def create(self, validated_data):
        value  = validated_data.pop('plaintext_value')
        secret = VaultSecret(**validated_data)
        secret.owner = self.context['request'].user
        secret.set_value(value)
        secret.save()
        return secret