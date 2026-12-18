import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from security.encryption import encrypt_data, decrypt_data


def test_encryption():
    original = "This is confidential information"

    encrypted = encrypt_data(original)
    decrypted = decrypt_data(encrypted)

    print("Original:", original)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)

    assert encrypted != original
    assert decrypted == original

    print("\nAES-256-GCM test passed!")


if __name__ == "__main__":
    test_encryption()