"""
sha256_salted.py

Phase 5.2:
SHA-256 with salt (basic mitigation)
"""

import hashlib
import os
import time


def generate_salt(length: int = 16) -> bytes:
    return os.urandom(length)


def hash_password(password: str, salt: bytes) -> str:
    return hashlib.sha256(salt + password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    password = "manparta"

    salt_1 = generate_salt()
    salt_2 = generate_salt()

    start = time.time()
    hash_1 = hash_password(password, salt_1)
    hash_2 = hash_password(password, salt_2)
    end = time.time()

    print("=== SHA-256 WITH SALT ===")
    print("Password :", password)
    print()
    print("User A Salt :", salt_1.hex())
    print("User A Hash :", hash_1)
    print()
    print("User B Salt :", salt_2.hex())
    print("User B Hash :", hash_2)
    print()
    print("Time (s) :", end - start)

