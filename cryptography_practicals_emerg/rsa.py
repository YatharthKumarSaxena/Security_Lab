from utils import ask_int, ask_prime, ask_yes_no, mod_inverse, gcd, require_prime

def rsa_menu():
    p = ask_prime("Enter prime p: ")
    q = ask_prime("Enter prime q (different from p): ")
    while q == p:
        print("p and q must be different.")
        q = ask_prime("Enter prime q: ")
    n = p * q
    phi = (p - 1) * (q - 1)
    print(f"n = p*q = {n}")
    print(f"phi(n) = (p-1)(q-1) = {phi}")
    e = ask_int("Enter public exponent e: ", 2, phi - 1)
    if gcd(e, phi) != 1:
        raise ValueError("e and phi(n) must be coprime: gcd(e, phi(n)) = 1.")
    d = mod_inverse(e, phi)
    print(f"Public key (e, n) = ({e}, {n})")
    print(f"Private key d = {d}")
    print("Enter a message as text. Each character is encrypted as its Unicode integer.")
    message = input("Plaintext: ")
    values = [ord(ch) for ch in message]
    if any(m >= n for m in values):
        raise ValueError(f"Each character code must satisfy 0 <= m < n. Here n={n}; choose larger primes.")
    cipher = [pow(m, e, n) for m in values]
    print("Plaintext integer blocks:", values)
    print("Encrypted ciphertext blocks:", cipher)
    if ask_yes_no():
        decrypted = [pow(c, d, n) for c in cipher]
        recovered = "".join(chr(m) for m in decrypted)
        print("Decrypted integer blocks:", decrypted)
        print("Recovered plaintext:", recovered)

def chosen_cipher_attack():
    print("Educational RSA chosen-ciphertext / modified-ciphertext demonstration.")
    p = ask_prime("Enter prime p: ")
    q = ask_prime("Enter prime q (different from p): ")
    while q == p:
        q = ask_prime("Enter a different prime q: ")
    n = p * q
    phi = (p - 1) * (q - 1)
    e = ask_int("Enter public exponent e: ", 2, phi - 1)
    if gcd(e, phi) != 1:
        raise ValueError("gcd(e, phi(n)) must be 1.")
    d = mod_inverse(e, phi)
    print(f"Public key = ({e}, {n}); private exponent d = {d} (demo only)")
    m = ask_int(f"Enter plaintext integer m (0 <= m < {n}): ", 0, n - 1)
    c = pow(m, e, n)
    print(f"Original ciphertext C = m^e mod n = {c}")
    x = ask_int(f"Choose X in Z_n* (1 <= X < {n}, gcd(X,n)=1): ", 1, n - 1)
    if gcd(x, n) != 1:
        raise ValueError("X must belong to Z_n*: gcd(X,n) must equal 1.")
    y = (c * pow(x, e, n)) % n
    print(f"Modified ciphertext Y = C * X^e mod n = {y}")
    z = pow(y, d, n)  # simulated decryption oracle
    print(f"Oracle returns Z = Y^d mod n = {z}")
    recovered = (z * mod_inverse(x, n)) % n
    print(f"Recovered m = Z * X^(-1) mod n = {recovered}")
    print("Attack successful:", recovered == m)

def cycling_attack():
    print("RSA cycling attack demonstration (small educational parameters only).")
    p = ask_prime("Enter prime p: ")
    q = ask_prime("Enter prime q (different from p): ")
    while q == p:
        q = ask_prime("Enter a different prime q: ")
    n = p * q
    phi = (p - 1) * (q - 1)
    e = ask_int("Enter public exponent e: ", 2, phi - 1)
    if gcd(e, phi) != 1:
        raise ValueError("gcd(e, phi(n)) must equal 1.")
    m = ask_int(f"Enter plaintext integer m (0 <= m < {n}): ", 0, n - 1)
    c = pow(m, e, n)
    print(f"C0 = ciphertext = {c}")
    current = c
    previous = c
    seen = set()
    for i in range(1, min(100000, n + 2)):
        current = pow(current, e, n)
        print(f"C{i} = {current}")
        if current == c:
            print(f"Cycle returned to C0 after {i} iterations.")
            print(f"According to the lecture's cycle relation, plaintext is C{i-1}.")
            print("Previous value:", previous)
            break
        if current in seen:
            print("A repeated value was found; this small demo did not return to C0.")
            break
        seen.add(current)
        previous = current
    else:
        print("Cycle limit reached.")
    print("Note: this is a toy demonstration, not a practical RSA attack.")
