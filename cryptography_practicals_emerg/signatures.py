import hashlib
from utils import ask_prime, ask_generator, ask_int, gcd, mod_inverse

def hash_int(message):
    return int.from_bytes(hashlib.sha256(message.encode("utf-8")).digest(), "big")

def elgamal_signature_menu():
    p = ask_prime("Enter prime p: ")
    g = ask_generator(p)
    x = ask_int("Enter signer's private key x (1 < x < p-1): ", 2, p - 2)
    y = pow(g, x, p)
    msg = input("Enter message to sign: ")
    h = hash_int(msg) % (p - 1)
    print(f"Hash value h = SHA256(message) mod (p-1) = {h}")
    while True:
        k = ask_int("Enter random k (1 < k < p-1): ", 2, p - 2)
        if gcd(k, p - 1) == 1:
            break
        print("Invalid k: gcd(k, p-1) must be 1 so inverse exists.")
    r = pow(g, k, p)
    s = (mod_inverse(k, p - 1) * (h - x * r)) % (p - 1)
    print(f"Public key (p,g,y)=({p},{g},{y}); private key x={x}")
    print(f"Signature (r,s)=({r},{s})")
    left = (pow(y, r, p) * pow(r, s, p)) % p
    right = pow(g, h, p)
    print(f"Verification: y^r * r^s mod p = {left}")
    print(f"              g^h mod p = {right}")
    print("Signature is", "VALID" if left == right else "INVALID")

def schnorr_menu():
    p = ask_prime("Enter prime p: ")
    # For a classroom-size implementation, find a prime q divisor of p-1.
    q_candidates = [q for q in range(2, p) if (p - 1) % q == 0 and _prime(q)]
    if not q_candidates:
        raise ValueError("p-1 must have a prime factor q.")
    print("Prime factors q of p-1:", q_candidates)
    q = ask_int("Choose q from the displayed list: ")
    if q not in q_candidates:
        raise ValueError("q must be a prime factor of p-1.")
    # Find a subgroup generator of order q.
    candidates = [g for g in range(2, p) if pow(g, q, p) == 1 and g != 1]
    if not candidates:
        raise ValueError("Could not find subgroup generator.")
    print("Possible subgroup generators:", candidates[:20])
    g = ask_int("Choose g from the displayed list: ")
    if g not in candidates:
        raise ValueError("g must have order q.")
    x = ask_int("Enter private key x (1 <= x < q): ", 1, q - 1)
    y = pow(g, x, p)
    msg = input("Enter message to sign: ")
    k = ask_int("Enter random k (1 <= k < q): ", 1, q - 1)
    r = pow(g, k, p)
    e = hash_int(msg + str(r)) % q
    s = (k + x * e) % q
    print(f"Public key (p,q,g,y)=({p},{q},{g},{y}); private x={x}")
    print(f"Commitment r = {r}; challenge e = {e}; response s = {s}")
    print(f"Signature (e,s)=({e},{s})")
    r2 = (pow(g, s, p) * pow(y, -e, p)) % p
    e2 = hash_int(msg + str(r2)) % q
    print(f"Verifier computes r'={r2}, e'={e2}")
    print("Signature is", "VALID" if e2 == e else "INVALID")

def dsa_menu():
    p = ask_prime("Enter prime p: ")
    q_candidates = [q for q in range(2, p) if (p - 1) % q == 0 and _prime(q)]
    if not q_candidates:
        raise ValueError("p-1 must have a prime factor q.")
    print("Prime factors q of p-1:", q_candidates)
    q = ask_int("Choose q from the displayed list: ")
    if q not in q_candidates:
        raise ValueError("q must be a prime factor of p-1.")
    gs = [g for g in range(2, p) if pow(g, q, p) == 1 and g != 1]
    if not gs:
        raise ValueError("No valid subgroup generator found.")
    print("Possible g values:", gs[:20])
    g = ask_int("Choose g from the displayed list: ")
    if g not in gs:
        raise ValueError("g must satisfy g^q mod p = 1 and g != 1.")
    x = ask_int("Enter private key x (1 <= x < q): ", 1, q - 1)
    y = pow(g, x, p)
    msg = input("Enter message to sign: ")
    h = hash_int(msg) % q
    k = ask_int("Enter random k (1 <= k < q): ", 1, q - 1)
    r = pow(g, k, p) % q
    if r == 0:
        raise ValueError("r became 0; choose another k.")
    s = (mod_inverse(k, q) * (h + x * r)) % q
    if s == 0:
        raise ValueError("s became 0; choose another k.")
    print(f"Public key (p,q,g,y)=({p},{q},{g},{y}); private x={x}")
    print(f"H(M) mod q = {h}")
    print(f"Signature (r,s)=({r},{s})")
    w = mod_inverse(s, q)
    u1 = (h * w) % q
    u2 = (r * w) % q
    v = (pow(g, u1, p) * pow(y, u2, p) % p) % q
    print(f"w={w}, u1={u1}, u2={u2}, v={v}")
    print("Signature is", "VALID" if r == v else "INVALID")

def _prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True
