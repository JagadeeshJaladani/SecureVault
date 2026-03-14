from django.db import models
from django.conf import settings

class AuditLog(models.Model):

    class EventType(models.TextChoices):
        LOGIN         = 'login',         'User Login'
        LOGOUT        = 'logout',        'User Logout'
        SECRET_CREATE = 'secret_create', 'Secret Created'
        SECRET_VIEW   = 'secret_view',   'Secret Viewed'
        SECRET_DELETE = 'secret_delete', 'Secret Deleted'
        SECRET_SHARE  = 'secret_share',  'Secret Shared'
        LOGIN_FAILED  = 'login_failed',  'Login Failed'

    user        = models.ForeignKey(settings.AUTH_USER_MODEL,
                      on_delete=models.SET_NULL, null=True, blank=True)
    event_type  = models.CharField(max_length=30, choices=EventType.choices)
    ip_address  = models.GenericIPAddressField(null=True, blank=True)
    user_agent  = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    timestamp   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    @classmethod
    def log(cls, request, event_type, description=''):
        ip = request.META.get('REMOTE_ADDR')
        ua = request.META.get('HTTP_USER_AGENT', '')[:255]
        cls.objects.create(
            user=request.user if request.user.is_authenticated else None,
            event_type=event_type,
            ip_address=ip,
            user_agent=ua,
            description=description,
        )

    def __str__(self):
        return f'{self.event_type} - {self.user} - {self.timestamp}'