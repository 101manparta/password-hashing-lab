# Password Hashing: Anti-Patterns and Best Practices

This repository demonstrates common password storage mistakes and
modern defensive techniques from a security engineering perspective.

The goal of this project is not to build an authentication system,
but to clearly show **why certain approaches fail** and **why modern
systems use slow, adaptive password hashing algorithms**.

---

## Project Overview

Password storage is one of the most commonly misunderstood areas
in software security. Many systems still rely on fast cryptographic
hash functions, assuming that hashing alone is sufficient.

This project breaks that assumption through a phased approach.

---

## Project Structure

password-hashing-lab/
├── README.md
├── src/
│ ├── sha256_plain.py
│ ├── sha256_salted.py
│ └── bcrypt_hash.py
└── venv/ (ignored)

---

## Phases Explained

### Phase 5.1 — SHA-256 without salt (Anti-Pattern)

- Demonstrates deterministic hashing
- Identical passwords always produce identical hashes
- Vulnerable to rainbow tables and precomputed attacks
- Extremely fast and unsafe for password storage

**Conclusion:** Cryptographically secure, but operationally dangerous.

---

### Phase 5.2 — SHA-256 with salt (Mitigation)

- Introduces a random, per-user salt
- Prevents precomputed and cross-user hash comparison attacks
- Still vulnerable to brute-force attacks due to fast hashing speed

**Conclusion:** Design improvement, but not a complete solution.

---

### Phase 5.3 — bcrypt (Industry Standard)

- Uses bcrypt with built-in salting
- Adaptive cost factor slows down hashing intentionally
- Significantly increases the cost of offline brute-force attacks
- Widely used in real-world systems

**Conclusion:** Correct approach for password storage.

---

## Key Security Takeaways

- Fast hash functions are unsuitable for password storage
- Salting alone does not prevent brute-force attacks
- Password hashing must be slow and configurable
- Defensive design prioritizes attacker cost over system convenience

---

## Disclaimer

This project is intended for educational and defensive security purposes only.
No offensive techniques or real user data are involved.
