#  CONFIGURATION 

CHARSET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Examples:
# CHARSET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

#  EXTENDED GCD 

def extendedGCD(a, b):
    if a == 0:
        return b, 0, 1

    g, x1, y1 = extendedGCD(b % a, a)

    x = y1 - (b // a) * x1
    y = x1

    return g, x, y


#  MODULAR INVERSE 

def modInverse(a, m):
    g, x, _ = extendedGCD(a % m, m)

    if g != 1:
        return -1

    return x % m


#  DETERMINANT 

def determinant(matrix):
    n = len(matrix)

    if n == 1:
        return matrix[0][0]

    if n == 2:
        return (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )

    det = 0

    for j in range(n):
        minor = [
            row[:j] + row[j + 1:]
            for row in matrix[1:]
        ]

        sign = (-1) ** j

        det += sign * matrix[0][j] * determinant(minor)

    return det


#  COFACTOR MATRIX 

def getCofactor(matrix, p, q):
    return [
        row[:q] + row[q + 1:]
        for i, row in enumerate(matrix)
        if i != p
    ]


#  MATRIX INVERSE 

def matrixInverse(matrix, mod):
    n = len(matrix)

    det = determinant(matrix) % mod
    det_inv = modInverse(det, mod)

    if det_inv == -1:
        raise ValueError(
            "Key matrix is not invertible modulo charset length."
        )

    # Calculate adjugate matrix
    adj = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            cofactor = getCofactor(matrix, i, j)

            minor = determinant(cofactor)

            if (i + j) % 2 == 1:
                minor = -minor

            # Transpose the cofactor matrix
            adj[j][i] = minor % mod

    # Inverse = adjugate * determinant inverse (mod m)
    inverse = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            inverse[i][j] = (
                adj[i][j] * det_inv
            ) % mod

    return inverse


#  MATRIX MULTIPLICATION 

def matrixMultiply(matrix, block, mod):
    n = len(matrix)
    result = []

    for i in range(n):
        total = 0

        for j in range(n):
            total += matrix[i][j] * block[j]

        result.append(total % mod)

    return result


#  PREPARE PLAINTEXT 

def prepareText(text, charset):
    clean = ""
    non_charset = []

    charset_set = set(charset)

    for position, ch in enumerate(text):

        if ch in charset_set:
            clean += ch

        elif len(ch.upper()) == 1 and ch.upper() in charset_set:
            clean += ch.upper()

        else:
            # Store original position and character
            non_charset.append((position, ch))

    original_clean_len = len(clean)

    return clean, non_charset, original_clean_len


#  ENCRYPTION 

def hillEncrypt(text, key, charset):
    mod = len(charset)
    n = len(key)

    if not charset:
        raise ValueError("Charset cannot be empty.")

    if len(set(charset)) != mod:
        raise ValueError("Charset must contain unique characters.")

    clean, non_charset, original_clean_len = prepareText(
        text, charset
    )

    # Character-to-number mapping
    char_to_num = {
        ch: i for i, ch in enumerate(charset)
    }

    # Padding character
    filler = "X" if "X" in char_to_num else charset[0]

    while len(clean) % n != 0:
        clean += filler

    cipher = ""

    # Encrypt blocks of size n
    for i in range(0, len(clean), n):

        block = [
            char_to_num[clean[i + j]]
            for j in range(n)
        ]

        encrypted = matrixMultiply(key, block, mod)

        for value in encrypted:
            cipher += charset[value]

    return cipher, non_charset, original_clean_len


#  DECRYPTION 

def hillDecrypt(cipher, key, charset, non_charset,
                original_clean_len):

    mod = len(charset)
    n = len(key)

    inverse_key = matrixInverse(key, mod)

    # Character-to-number mapping
    char_to_num = {
        ch: i for i, ch in enumerate(charset)
    }

    decrypted_chars = ""

    # Decrypt blocks of size n
    for i in range(0, len(cipher), n):

        block = [
            char_to_num[cipher[i + j]]
            for j in range(n)
        ]

        decrypted = matrixMultiply(
            inverse_key, block, mod
        )

        for value in decrypted:
            decrypted_chars += charset[value]

    # Remove padding
    decrypted_chars = decrypted_chars[:original_clean_len]

    # Restore non-charset characters
    result = list(decrypted_chars)

    for position, ch in non_charset:
        result.insert(position, ch)

    return "".join(result)


#  MAIN PROGRAM 

while True:

    print("\n========== HILL CIPHER ==========")
    print("1. Encrypt ")
    print("2. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 2:
        print("\nExiting Program.")
        break

    elif choice == 1:

        # Validate charset
        if not CHARSET or len(set(CHARSET)) != len(CHARSET):
            print("Error: Charset must be non-empty and unique.")
            continue

        mod = len(CHARSET)

        print("\nCharset:", CHARSET)
        print("Charset length (modulus):", mod)

        # Dynamic matrix size
        n = int(input("Enter key matrix size n (for n x n): "))

        if n < 1:
            print("Matrix size must be positive.")
            continue

        # Input key matrix
        key = []

        print(f"\nEnter {n}x{n} key matrix:")

        for i in range(n):
            row = []

            for j in range(n):
                value = int(
                    input(f"Key[{i}][{j}]: ")
                )

                row.append(value)

            key.append(row)

        # Validate key matrix
        det = determinant(key)
        det_mod = det % mod
        det_inv = modInverse(det_mod, mod)

        print("\nDeterminant:", det)
        print("Determinant mod", mod, ":", det_mod)

        if gcd(det_mod, mod) != 1:
            print("Error: Key matrix is not invertible.")
            print("Choose another key matrix.")
            continue

        print("Determinant inverse mod", mod, ":", det_inv)

        # Input plaintext
        text = input("\nEnter plaintext: ")

        # Encryption
        cipher, non_charset, original_clean_len = hillEncrypt(
            text, key, CHARSET
        )

        print("Encrypted text:", cipher)

        # Decryption
        dec_choice = input(
            "Do you want to decrypt? (y/n): "
        ).strip().lower()

        if dec_choice == "y":

            decrypted = hillDecrypt(
                cipher,
                key,
                CHARSET,
                non_charset,
                original_clean_len
            )

            print("Decrypted text:", decrypted)

    else:
        print("Invalid choice. Please try again.")