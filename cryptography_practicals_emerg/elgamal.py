from utils import ask_prime, ask_generator, ask_int, ask_yes_no, mod_inverse

def elgamal_menu():
    p = ask_prime("Enter prime p: ")
    g = ask_generator(p)
    x = ask_int("Enter receiver's private key x (1 <= x <= p-2): ", 1, p - 2)
    y = pow(g, x, p)
    print(f"Public key (p, g, y) = ({p}, {g}, {y})")
    print(f"Private key x = {x}")
    m = ask_int(f"Enter plaintext integer M (0 <= M <= {p-1}): ", 0, p - 1)
    k = ask_int(f"Enter random ephemeral key k (1 <= k <= {p-1}): ", 1, p - 1)
    c1 = pow(g, k, p)
    c2 = (m * pow(y, k, p)) % p
    print(f"C1 = g^k mod p = {c1}")
    print(f"C2 = M*y^k mod p = {c2}")
    print(f"Ciphertext = ({c1}, {c2})")
    if ask_yes_no():
        shared = pow(c1, x, p)
        inverse = mod_inverse(shared, p)
        recovered = (c2 * inverse) % p
        print(f"C1^x mod p = {shared}")
        print(f"(C1^x)^(-1) mod p = {inverse}")
        print(f"Decrypted M = C2 * inverse mod p = {recovered}")
