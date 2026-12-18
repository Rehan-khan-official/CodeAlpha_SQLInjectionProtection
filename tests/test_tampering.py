import sys
import os
import base64
import pytest

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from security.encryption import encrypt_data, decrypt_data
from cryptography.exceptions import InvalidTag


def test_tampering_detection():
    original = "Confidential information 12345"

    encrypted = encrypt_data(original)

    raw_data = bytearray(base64.b64decode(encrypted))
    raw_data[12] ^= 1

    tampered_data = base64.b64encode(raw_data).decode("utf-8")

    with pytest.raises(InvalidTag):
        decrypt_data(tampered_data)