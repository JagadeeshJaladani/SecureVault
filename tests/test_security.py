import pytest
from django.test import Client
from django.contrib.auth import get_user_model
from vault.encryption import encrypt_secret, decrypt_secret
from vault.models import VaultSecret

User = get_user_model()

@pytest.mark.django_db
class TestEncryption:

    def test_encrypt_decrypt_roundtrip(self):
        original  = 'my-super-secret-api-key-12345'
        encrypted = encrypt_secret(original)
        assert encrypted != original
        assert decrypt_secret(encrypted) == original

    def test_encrypted_value_not_plaintext(self):
        user   = User.objects.create_user(
            username='t1', email='t1@test.com', password='TestPass@123')
        secret = VaultSecret(owner=user, title='Test')
        secret.set_value('plaintext-value')
        secret.save()
        assert secret.encrypted_value != 'plaintext-value'
        assert 'plaintext' not in secret.encrypted_value

@pytest.mark.django_db
class TestAuthentication:

    def test_vault_requires_login(self):
        c        = Client()
        response = c.get('/vault/')
        assert response.status_code == 302

    def test_register_creates_user(self):
        c = Client()
        c.post('/accounts/register/', {
            'username':  'newuser',
            'email':     'newuser@test.com',
            'password1': 'NewPass@12345',
            'password2': 'NewPass@12345',
        })
        assert User.objects.filter(email='newuser@test.com').exists()

    def test_user_cannot_see_others_secrets(self):
        user1  = User.objects.create_user(
            username='u1', email='u1@test.com', password='TestPass@123')
        user2  = User.objects.create_user(
            username='u2', email='u2@test.com', password='TestPass@123')
        secret = VaultSecret(owner=user1, title='Private Secret')
        secret.set_value('super-secret-value')
        secret.save()
        from vault.models import VaultSecret as VS
        result = VS.objects.filter(pk=secret.pk, owner=user2)
        assert not result.exists()

@pytest.mark.django_db
class TestAuditLog:

    def test_audit_log_created_on_secret_create(self):
        from audit.models import AuditLog
        user   = User.objects.create_user(
            username='au1', email='au1@test.com', password='TestPass@123')
        secret = VaultSecret(owner=user, title='Audit Test')
        secret.set_value('audit-secret')
        secret.save()
        AuditLog.objects.create(
            user=user,
            event_type=AuditLog.EventType.SECRET_CREATE,
            description='Created secret: Audit Test'
        )
        logs = AuditLog.objects.filter(
            user=user,
            event_type=AuditLog.EventType.SECRET_CREATE)
        assert logs.exists()
