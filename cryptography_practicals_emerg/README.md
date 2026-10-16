# Information Security - Python Cryptography Practicals

## Included programs
1. RSA encryption and decryption
2. ElGamal encryption and decryption
3. Diffie-Hellman key exchange
4. ElGamal digital signature
5. Schnorr digital signature
6. Digital Signature Algorithm (DSA)
7. RSA chosen-ciphertext / modified-ciphertext demonstration
8. RSA cycling attack demonstration
9. Diffie-Hellman discrete-log brute-force demonstration
10. Diffie-Hellman man-in-the-middle demonstration
11. Gronsfeld cipher
12. SHA-256 integrity check and HMAC

## Run
Python 3.8 or newer is recommended. No third-party packages are required.

```bash
python3 main.py
```

## Input validation included
- Prime-number validation for p and q
- p and q must be different where required
- RSA checks gcd(e, phi(n)) = 1 and computes modular inverse
- ElGamal checks 0 <= M <= p-1 and validates generator
- ElGamal signature checks gcd(k, p-1) = 1
- DSA/Schnorr validate subgroup parameters and key ranges
- Modular inverse errors are handled
- Gronsfeld accepts digits-only keys

## Notes
These are classroom-sized demonstrations for learning and practical examinations, not production cryptographic implementations. Small primes, manual nonces, textbook RSA, and simplified attack demonstrations are insecure for real-world use.

The RSA chosen-ciphertext module simulates a decryption oracle locally to demonstrate the lecture's modified ciphertext relation:
Y = C * X^e mod n; Z = Y^d mod n; m = Z * X^(-1) mod n.

Diffie-Hellman does not encrypt/decrypt a message; it establishes a shared secret. Digital-signature programs generate and verify signatures rather than decrypting messages.
