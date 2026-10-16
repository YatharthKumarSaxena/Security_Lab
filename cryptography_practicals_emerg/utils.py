import math

def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def require_prime(n, label="number"):
    if not is_prime(n):
        raise ValueError(f"{label} must be a prime number.")

def gcd(a, b):
    return math.gcd(a, b)

def mod_inverse(a, m):
    if m <= 1:
        raise ValueError("Modulus must be greater than 1.")
    if gcd(a, m) != 1:
        raise ValueError(f"Modular inverse does not exist because gcd({a}, {m}) != 1.")
    return pow(a, -1, m)

def ask_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Enter a value >= {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Enter a value <= {maximum}.")
                continue
            return value
        except ValueError:
            print("Please enter an integer.")

def ask_prime(prompt):
    while True:
        p = ask_int(prompt, 2)
        if is_prime(p):
            return p
        print("Not a prime number. Try again.")

def ask_yes_no(prompt="Do you want to decrypt? (y/n): "):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please enter y or n.")

def is_primitive_root(g, p):
    if not is_prime(p) or not (1 < g < p):
        return False
    phi = p - 1
    factors = set()
    x = phi
    d = 2
    while d * d <= x:
        if x % d == 0:
            factors.add(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        factors.add(x)
    return all(pow(g, phi // factor, p) != 1 for factor in factors)

def ask_generator(p, prompt="Enter generator g: "):
    while True:
        g = ask_int(prompt, 2, p - 1)
        if is_primitive_root(g, p):
            return g
        print("g is not a primitive root modulo p. Try another value.")

def print_pair(label, pair):
    print(f"{label}: ({pair[0]}, {pair[1]})")
