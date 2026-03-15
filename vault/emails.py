from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings

def send_shared_link_viewed_email(owner, secret_title, viewer_ip):
    subject = '👁️ Someone viewed your shared secret!'
    message = f'''
Hello {owner.username},

Someone just viewed your shared secret on SecureVault!

📋 Secret: {secret_title}
🌐 Viewer IP: {viewer_ip}
⏰ Time: just now

If this was not you, please check your shared links immediately.

🛡️ SecureVault Security Team
    '''
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [owner.email],
        fail_silently=True,
    )

def send_lockout_email(username, ip_address):
    subject = '🔒 Your SecureVault account has been locked!'
    message = f'''
Hello {username},

Your SecureVault account has been locked due to too many failed login attempts.

🌐 IP Address: {ip_address}
⏰ Lockout duration: 1 hour

If this was not you, your account may be under attack!

🛡️ SecureVault Security Team
    '''
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [username],
        fail_silently=True,
    )

def send_new_login_email(user, ip_address):
    subject = '✅ New login to your SecureVault account'
    message = f'''
Hello {user.username},

A new login was detected on your SecureVault account.

🌐 IP Address: {ip_address}
⏰ Time: just now

If this was not you, please change your password immediately!

🛡️ SecureVault Security Team
    '''
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=True,
    )

def send_secret_deleted_email(user, secret_title):
    subject = '🗑️ A secret was deleted from your SecureVault'
    message = f'''
Hello {user.username},

A secret has been deleted from your SecureVault account.

📋 Secret: {secret_title}
⏰ Time: just now

If this was not you, please login and check your vault immediately!

🛡️ SecureVault Security Team
    '''
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=True,
    )