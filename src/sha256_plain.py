"""
sha256_plain.py

Anti-pattern #1:
Using SHA-256 without salt for password storage.
"""

import hashlib
import time


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    password = "manparta"

    start = time.time()
    hashed = hash_password(password)
    end = time.time()

    print("=== SHA-256 WITHOUT SALT ===")
    print("Password :", password)
    print("Hash     :", hashed)
    print("Time (s) :", end - start)
