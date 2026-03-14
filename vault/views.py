from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import VaultSecret, SecretShare
from audit.models import AuditLog

@login_required
def vault_home(request):
    secrets = VaultSecret.objects.filter(owner=request.user)
    return render(request, 'vault/home.html', {'secrets': secrets})

@login_required
def create_secret(request):
    if request.method == 'POST':
        title    = request.POST.get('title')
        value    = request.POST.get('value')
        category = request.POST.get('category', 'other')
        secret   = VaultSecret(owner=request.user, title=title, category=category)
        secret.set_value(value)
        secret.save()
        # AUDIT LOG
        AuditLog.log(request, AuditLog.EventType.SECRET_CREATE,
                     description=f'Created secret: {title}')
        messages.success(request, f'Secret "{title}" saved securely! 🔐')
        return redirect('vault_home')
    return render(request, 'vault/create.html',
                  {'categories': VaultSecret.SecretCategory.choices})

@login_required
def view_secret(request, pk):
    secret    = get_object_or_404(VaultSecret, pk=pk, owner=request.user)
    decrypted = secret.get_value()
    # AUDIT LOG
    AuditLog.log(request, AuditLog.EventType.SECRET_VIEW,
                 description=f'Viewed secret: {secret.title}')
    return render(request, 'vault/detail.html',
                  {'secret': secret, 'value': decrypted})

@login_required
def delete_secret(request, pk):
    secret = get_object_or_404(VaultSecret, pk=pk, owner=request.user)
    if request.method == 'POST':
        # AUDIT LOG
        AuditLog.log(request, AuditLog.EventType.SECRET_DELETE,
                     description=f'Deleted secret: {secret.title}')
        secret.delete()
        messages.success(request, 'Secret deleted.')
        return redirect('vault_home')
    return render(request, 'vault/confirm_delete.html', {'secret': secret})

@login_required
def create_share_link(request, pk):
    secret    = get_object_or_404(VaultSecret, pk=pk, owner=request.user)
    expiry    = timezone.now() + timedelta(hours=24)
    share     = SecretShare.objects.create(secret=secret, expires_at=expiry)
    share_url = request.build_absolute_uri(f'/vault/shared/{share.share_token}/')
    # AUDIT LOG
    AuditLog.log(request, AuditLog.EventType.SECRET_SHARE,
                 description=f'Shared secret: {secret.title}')
    return render(request, 'vault/share_link.html',
                  {'share_url': share_url, 'share': share, 'secret': secret})

def view_shared_secret(request, token):
    share = get_object_or_404(SecretShare, share_token=token)
    if share.is_expired():
        return render(request, 'vault/expired.html', status=410)
    decrypted = share.secret.get_value()
    return render(request, 'vault/shared_view.html',
                  {'secret': share.secret, 'value': decrypted})