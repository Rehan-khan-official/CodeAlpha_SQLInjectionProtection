import os
import base64
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def get_encryption_key():
    key_value = os.environ.get("AES_SECRET_KEY")

    if not key_value:
        raise RuntimeError("Encryption key is missing")

    try:
        key = base64.b64decode(key_value, validate=True)
    except Exception as exc:
        raise RuntimeError("Invalid encryption key format") from exc

    if len(key) != 32:
        raise RuntimeError("AES-256 requires a 32-byte key")

    return key


def encrypt_data(plaintext):
    key = get_encryption_key()

    aesgcm = AESGCM(key)

    nonce = os.urandom(12)

    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext.encode("utf-8"),
        None
    )

    encrypted_data = nonce + ciphertext

    return base64.b64encode(encrypted_data).decode("utf-8")


def decrypt_data(encrypted_text):
    key = get_encryption_key()

    aesgcm = AESGCM(key)

    encrypted_data = base64.b64decode(
        encrypted_text,
        validate=True
    )

    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]

    if len(nonce) != 12 or len(ciphertext) < 16:
        raise ValueError("Invalid encrypted data")

    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return plaintext.decode("utf-8")