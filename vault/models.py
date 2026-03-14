from django.db import models
from django.conf import settings
from .encryption import encrypt_secret, decrypt_secret
import uuid

class VaultSecret(models.Model):

    class SecretCategory(models.TextChoices):
        PASSWORD = 'password', 'Password'
        API_KEY  = 'api_key',  'API Key'
        NOTE     = 'note',     'Secure Note'
        OTHER    = 'other',    'Other'

    id               = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner            = models.ForeignKey(settings.AUTH_USER_MODEL,
                           on_delete=models.CASCADE, related_name='secrets')
    title            = models.CharField(max_length=200)
    category         = models.CharField(max_length=20,
                           choices=SecretCategory.choices,
                           default=SecretCategory.OTHER)
    encrypted_value  = models.TextField()
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def set_value(self, plaintext: str):
        self.encrypted_value = encrypt_secret(plaintext)

    def get_value(self) -> str:
        return decrypt_secret(self.encrypted_value)

    def __str__(self):
        return f'{self.title} ({self.owner.email})'
    
class SecretShare(models.Model):

    class ShareRole(models.TextChoices):
        VIEWER = 'viewer', 'Viewer'
        OWNER  = 'owner',  'Owner'

    secret      = models.ForeignKey(VaultSecret, on_delete=models.CASCADE,
                      related_name='shares')
    shared_with = models.ForeignKey(settings.AUTH_USER_MODEL,
                      on_delete=models.CASCADE, null=True, blank=True)
    role        = models.CharField(max_length=10, choices=ShareRole.choices,
                      default=ShareRole.VIEWER)
    share_token = models.UUIDField(default=uuid.uuid4, unique=True)
    expires_at  = models.DateTimeField()
    created_at  = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        from django.utils import timezone
        return timezone.now() > self.expires_at

    def __str__(self):
        return f'Share: {self.secret.title} ({self.role})'