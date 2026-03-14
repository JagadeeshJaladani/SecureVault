from cryptography.fernet import Fernet
from decouple import config

def get_fernet():
    key = config('ENCRYPTION_KEY').encode()
    return Fernet(key)

def encrypt_secret(plaintext: str) -> str:
    f = get_fernet()
    return f.encrypt(plaintext.encode()).decode()

def decrypt_secret(ciphertext: str) -> str:
    f = get_fernet()
    return f.decrypt(ciphertext.encode()).decode()