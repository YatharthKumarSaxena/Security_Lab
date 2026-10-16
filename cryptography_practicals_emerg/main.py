from rsa import rsa_menu, chosen_cipher_attack, cycling_attack
from diffie_hellman import dh_menu, discrete_log_demo, mitm_demo
from elgamal import elgamal_menu
from signatures import elgamal_signature_menu, schnorr_menu, dsa_menu
from classical import gronsfeld_menu
from integrity import integrity_menu

MENU = {
    "1": ("RSA Encryption / Decryption", rsa_menu),
    "2": ("ElGamal Encryption / Decryption", elgamal_menu),
    "3": ("Diffie-Hellman Key Exchange", dh_menu),
    "4": ("ElGamal Digital Signature", elgamal_signature_menu),
    "5": ("Schnorr Digital Signature", schnorr_menu),
    "6": ("Digital Signature Algorithm (DSA)", dsa_menu),
    "7": ("RSA Chosen Ciphertext Attack (Modified Ciphertext)", chosen_cipher_attack),
    "8": ("RSA Cycling Attack Demonstration", cycling_attack),
    "9": ("Diffie-Hellman Discrete Log Attack", discrete_log_demo),
    "10": ("Diffie-Hellman Man-in-the-Middle Demonstration", mitm_demo),
    "11": ("Gronsfeld Cipher", gronsfeld_menu),
    "12": ("Hash Function and Message Integrity / MAC", integrity_menu),
}

def main():
    while True:
        print("\\n" + "=" * 64)
        print("       INFORMATION SECURITY - CRYPTOGRAPHY PRACTICALS")
        print("=" * 64)
        for key, (name, _) in MENU.items():
            print(f"{key:>2}. {name}")
        print(" 0. Exit")
        choice = input("\\nEnter your choice: ").strip()
        if choice == "0":
            print("Exiting. All the best for your practical!")
            break
        item = MENU.get(choice)
        if not item:
            print("Invalid choice. Please select a valid menu number.")
            continue
        print(f"\\n--- {item[0]} ---")
        try:
            item[1]()
        except (ValueError, ArithmeticError) as exc:
            print(f"Input/calculation error: {exc}")
        except KeyboardInterrupt:
            print("\\nOperation cancelled.")
        input("\\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    main()
