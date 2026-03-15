from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from django_otp.plugins.otp_totp.models import TOTPDevice
from django_ratelimit.decorators import ratelimit
import qrcode, io, base64
from .forms import RegisterForm
from vault.emails import send_lockout_email

@ratelimit(key='ip', rate='5/m', method='POST', block=True)
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created! Please log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def setup_2fa(request):
    user = request.user
    device, created = TOTPDevice.objects.get_or_create(
        user=user, name='default'
    )
    uri = device.config_url
    qr = qrcode.make(uri)
    buf = io.BytesIO()
    qr.save(buf, format='PNG')
    qr_b64 = base64.b64encode(buf.getvalue()).decode()
    if request.method == 'POST':
        token = request.POST.get('token')
        if device.verify_token(token):
            device.confirmed = True
            device.save()
            user.is_2fa_enabled = True
            user.save()
            messages.success(request, '2FA enabled successfully!')
            return redirect('vault_home')
        messages.error(request, 'Invalid code. Try again.')
    return render(request, 'accounts/setup_2fa.html', {'qr_code': qr_b64})