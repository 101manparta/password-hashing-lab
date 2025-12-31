"""
bcrypt_hash.py

Phase 5.3:
Password hashing using bcrypt (industry standard)
"""

import bcrypt
import time


def hash_password(password: str, cost: int = 12) -> bytes:
    salt = bcrypt.gensalt(rounds=cost)
    return bcrypt.hashpw(password.encode("utf-8"), salt)


def verify_password(password: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(password.encode("utf-8"), hashed)


if __name__ == "__main__":
    password = "manparta"

    print("=== BCRYPT PASSWORD HASHING ===")

    start = time.time()
    hashed = hash_password(password, cost=12)
    end = time.time()

    print("Password :", password)
    print("Hash     :", hashed.decode())
    print("Time (s) :", end - start)

    print("\nVerification test:")
    print("Correct password :", verify_password("manparta", hashed))
    print("Wrong password   :", verify_password("wrongpass", hashed))
