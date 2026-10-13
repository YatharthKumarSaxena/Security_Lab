# CONFIGURATION

charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*() .,"


# MODULAR INVERSE

def mod_inverse(a, m):

    a %= m

    for i in range(1, m):

        if (a * i) % m == 1:
            return i

    return None


# MATRIX OPERATIONS

def matrix_multiply(A, B, m):

    rows = len(A)
    cols = len(B[0])
    common = len(B)

    result = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):

            for k in range(common):
                result[i][j] += A[i][k] * B[k][j]

            result[i][j] %= m

    return result


def matrix_mod_inverse(matrix, m):

    n = len(matrix)

    # Create augmented matrix [A | I]

    aug = []

    for i in range(n):

        row = [x % m for x in matrix[i]]

        for j in range(n):
            row.append(1 if i == j else 0)

        aug.append(row)

    # Gauss-Jordan elimination modulo m

    for col in range(n):

        pivot = -1

        for row in range(col, n):

            if mod_inverse(aug[row][col], m) is not None:
                pivot = row
                break

        if pivot == -1:
            return None

        aug[col], aug[pivot] = aug[pivot], aug[col]

        inv = mod_inverse(aug[col][col], m)

        aug[col] = [(x * inv) % m for x in aug[col]]

        for row in range(n):

            if row != col:

                factor = aug[row][col]

                aug[row] = [
                    (aug[row][j] - factor * aug[col][j]) % m
                    for j in range(2 * n)
                ]

    inverse = [
        row[n:] for row in aug
    ]

    # Verify the inverse

    identity = matrix_multiply(matrix, inverse, m)

    for i in range(n):
        for j in range(n):

            expected = 1 if i == j else 0

            if identity[i][j] != expected:
                return None

    return inverse


# GET KEY MATRIX

def get_key_matrix():

    while True:

        try:

            n = int(input("Enter key matrix size (n): "))

            if n <= 0:
                print("Matrix size must be positive!")
                continue

            matrix = []

            print("Enter each row of the key matrix.")
            print("Separate elements using spaces.")

            for i in range(n):

                row = list(
                    map(
                        int,
                        input(f"Row {i + 1}: ").split()
                    )
                )

                if len(row) != n:
                    raise ValueError(
                        f"Each row must contain exactly {n} elements."
                    )

                matrix.append(row)

            return matrix

        except ValueError as e:

            print("Invalid input:", e)
            print("Please enter the key matrix again.\n")


# PREPARE PLAINTEXT

def prepare_text(text, charset, block_size):

    text = text.upper()

    for ch in text:

        if ch not in charset:
            raise ValueError(
                f"Invalid character: {repr(ch)}"
            )

    original_length = len(text)

    # Padding to make length a multiple of block size

    padding = (-len(text)) % block_size

    text += charset[0] * padding

    return text, original_length


# TRANSFORM BLOCK

def transform_block(block, matrix, charset):

    m = len(charset)

    vector = [
        [charset.index(ch)]
        for ch in block
    ]

    result = matrix_multiply(matrix, vector, m)

    return ''.join(
        charset[result[i][0]]
        for i in range(len(result))
    )


# ENCRYPTION

def encrypt(plaintext, key_matrix, charset):

    n = len(key_matrix)

    prepared, original_length = prepare_text(
        plaintext,
        charset,
        n
    )

    ciphertext = ''

    for i in range(0, len(prepared), n):

        block = prepared[i:i + n]

        ciphertext += transform_block(
            block,
            key_matrix,
            charset
        )

    return ciphertext, original_length


# DECRYPTION

def decrypt(ciphertext, key_matrix, charset, original_length=None):

    n = len(key_matrix)

    if len(ciphertext) % n != 0:
        raise ValueError(
            "Ciphertext length must be a multiple of key size!"
        )

    inverse_matrix = matrix_mod_inverse(
        key_matrix,
        len(charset)
    )

    if inverse_matrix is None:
        raise ValueError(
            "Key matrix has no modular inverse. "
            "Choose a different key matrix."
        )

    plaintext = ''

    for i in range(0, len(ciphertext), n):

        block = ciphertext[i:i + n]

        plaintext += transform_block(
            block,
            inverse_matrix,
            charset
        )

    # Remove padding when original length is known

    if original_length is not None:
        plaintext = plaintext[:original_length]

    return plaintext


# DISPLAY MATRIX

def display_matrix(matrix):

    for row in matrix:
        print(' '.join(map(str, row)))


# MAIN PROGRAM

while True:

    print("\n===== GENERAL HILL CIPHER =====")
    print("1. Encrypt Text")
    print("2. Decrypt Text")
    print("3. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == '3':

        print("Program exited.")
        break

    elif choice in ('1', '2'):

        # VALIDATE CHARACTER SET

        if len(set(charset)) != len(charset):
            print("Error: Character set must contain unique characters!")
            continue

        try:

            # GET KEY

            key_matrix = get_key_matrix()

            n = len(key_matrix)
            m = len(charset)

            print("\nKey Matrix:")
            display_matrix(key_matrix)

            # CHECK MATRIX INVERTIBILITY

            inverse_matrix = matrix_mod_inverse(
                key_matrix,
                m
            )

            if inverse_matrix is None:

                print(
                    "\nError: Key matrix is not invertible "
                    "modulo", m
                )

                print(
                    "Choose another key matrix "
                    "whose determinant is coprime to", m
                )

                continue

            print("\nInverse Key Matrix:")
            display_matrix(inverse_matrix)

            # ENCRYPTION

            if choice == '1':

                plaintext = input(
                    "\nEnter plaintext: "
                ).upper()

                ciphertext, original_length = encrypt(
                    plaintext,
                    key_matrix,
                    charset
                )

                print("\nOriginal Text:", plaintext)
                print("Encrypted Text:", ciphertext)

                # OPTIONAL DECRYPTION

                answer = input(
                    "\nDo you want to decrypt? (yes/no): "
                ).strip().lower()

                if answer in ('yes', 'y'):

                    decrypted = decrypt(
                        ciphertext,
                        key_matrix,
                        charset,
                        original_length
                    )

                    print("Decrypted Text:", decrypted)

            # DECRYPTION

            else:

                ciphertext = input(
                    "\nEnter ciphertext: "
                ).upper()

                for ch in ciphertext:

                    if ch not in charset:
                        raise ValueError(
                            f"Invalid ciphertext character: {repr(ch)}"
                        )

                if len(ciphertext) % n != 0:

                    print(
                        "Error: Ciphertext length must be "
                        "a multiple of", n
                    )

                    continue

                original_length = input(
                    "Enter original plaintext length "
                    "(press Enter if unknown): "
                ).strip()

                if original_length:

                    original_length = int(original_length)

                    if not 0 <= original_length <= len(ciphertext):
                        raise ValueError(
                            "Original length must be between "
                            "0 and ciphertext length."
                        )

                else:

                    original_length = None

                decrypted = decrypt(
                    ciphertext,
                    key_matrix,
                    charset,
                    original_length
                )

                print("\nDecrypted Text:", decrypted)

        except ValueError as e:

            print("\nError:", e)

    else:

        print("Invalid choice!")