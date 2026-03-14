from django.contrib import admin
from .models import AuditLog

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display  = ['timestamp', 'event_type', 'user', 'ip_address', 'description']
    list_filter   = ['event_type', 'timestamp']
    search_fields = ['user__email', 'ip_address', 'description']
    readonly_fields = ['timestamp', 'event_type', 'user',
                       'ip_address', 'user_agent', 'description']

    def has_add_permission(self, request):
        return False  # Nobody can manually add audit logs

    def has_delete_permission(self, request, obj=None):
        return False  # Nobody can delete audit logs