# 🔐 SecureVault

A secure credentials manager built with Django, featuring AES-256 encryption, JWT REST API, 2FA, RBAC, and audit logging.

## 🚀 Features

- **AES-256 Encryption** — All secrets encrypted before storing in database
- **JWT REST API** — Secure API with token authentication
- **Two-Factor Authentication (2FA)** — TOTP based 2FA with QR code
- **RBAC** — Role-based access control with secret sharing
- **Audit Logging** — Every action tracked with user, IP and timestamp
- **Brute Force Protection** — Account lockout after 5 failed attempts
- **Security Headers** — XSS, CSRF, Clickjacking protection

## 🛠️ Tech Stack

- Python, Django 5.1, PostgreSQL
- Django REST Framework, SimpleJWT
- Cryptography (Fernet/AES-256)
- Django-OTP, Django-Axes
- Pytest, Tailwind CSS

## ⚙️ Setup
```bash
git clone https://github.com/JagadeeshJaladani/SecureVault.git
cd SecureVault
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## 🧪 Tests
```bash
pytest tests/test_security.py -v
```
```

Press **Ctrl + S** then run:
```
git add README.md
git commit -m "Add README"
git push