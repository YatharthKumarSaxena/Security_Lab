from utils import ask_prime, ask_generator, ask_int

def dh_menu():
    p = ask_prime("Enter public prime p: ")
    g = ask_generator(p)
    a = ask_int("Enter Alice private key a (1 <= a < p): ", 1, p - 1)
    b = ask_int("Enter Bob private key b (1 <= b < p): ", 1, p - 1)
    A = pow(g, a, p)
    B = pow(g, b, p)
    ka = pow(B, a, p)
    kb = pow(A, b, p)
    print(f"Alice public key A = g^a mod p = {A}")
    print(f"Bob public key B = g^b mod p = {B}")
    print(f"Alice shared secret K = B^a mod p = {ka}")
    print(f"Bob shared secret K = A^b mod p = {kb}")
    print("Shared secrets match:", ka == kb)

def discrete_log_demo():
    print("Small-number brute-force demonstration of the Discrete Logarithm Problem.")
    p = ask_prime("Enter prime p: ")
    g = ask_int("Enter base g (1 < g < p): ", 2, p - 1)
    A = ask_int("Enter public value A (0 <= A < p): ", 0, p - 1)
    found = None
    value = 1
    for exponent in range(0, p):
        if value == A:
            found = exponent
            break
        value = (value * g) % p
    if found is None:
        print("No exponent found in the searched range.")
    else:
        print(f"Recovered exponent a = {found}, because {g}^{found} mod {p} = {A}")
        print("This brute-force method is only for small classroom examples.")

def mitm_demo():
    print("Toy Diffie-Hellman MITM demonstration (illustrates lack of authentication).")
    p = ask_prime("Enter prime p: ")
    g = ask_int("Enter base g (1 < g < p): ", 2, p - 1)
    a = ask_int("Alice private key a: ", 1, p - 1)
    b = ask_int("Bob private key b: ", 1, p - 1)
    eve1 = ask_int("Eve's secret for Alice-side connection: ", 1, p - 1)
    eve2 = ask_int("Eve's secret for Bob-side connection: ", 1, p - 1)
    A = pow(g, a, p)
    B = pow(g, b, p)
    E1 = pow(g, eve1, p)
    E2 = pow(g, eve2, p)
    alice_eve = pow(E1, a, p)
    eve_alice = pow(A, eve1, p)
    eve_bob = pow(B, eve2, p)
    bob_eve = pow(E2, b, p)
    print(f"Alice sends A={A}; Eve substitutes E1={E1} toward Bob.")
    print(f"Bob sends B={B}; Eve substitutes E2={E2} toward Alice.")
    print(f"Alice's key with Eve = {alice_eve}; Eve's matching key = {eve_alice}")
    print(f"Bob's key with Eve = {bob_eve}; Eve's matching key = {eve_bob}")
    print("Eve can establish two different shared secrets because public keys were unauthenticated.")
