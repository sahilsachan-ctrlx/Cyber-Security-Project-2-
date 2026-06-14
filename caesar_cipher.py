from datetime import datetime

class CaesarCipher:

    @staticmethod
    def encrypt(text, shift):
        result = ""

        for char in text:
            if char.isalpha():
                shift_base = 65 if char.isupper() else 97
                result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
            else:
                result += char

        return result

    @staticmethod
    def decrypt(text, shift):
        return CaesarCipher.encrypt(text, -shift)


def save_history(operation, original, result, shift):
    with open("encryption_history.txt", "a") as file:
        file.write(
            f"\n[{datetime.now()}]\n"
            f"Operation : {operation}\n"
            f"Shift Key : {shift}\n"
            f"Input     : {original}\n"
            f"Output    : {result}\n"
            f"{'-'*50}\n"
        )


def main():
    print("=" * 60)
    print("      DECODELABS - ENCRYPTION & DECRYPTION TOOL")
    print("=" * 60)

    while True:
        print("\n1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Exit")

        choice = input("\nSelect Option: ")

        if choice == "1":
            text = input("Enter Text: ")

            try:
                shift = int(input("Enter Shift Key: "))
            except ValueError:
                print("Invalid Shift Key!")
                continue

            encrypted = CaesarCipher.encrypt(text, shift)

            print("\nEncrypted Text:")
            print(encrypted)

            save_history("Encryption", text, encrypted, shift)

        elif choice == "2":
            text = input("Enter Encrypted Text: ")

            try:
                shift = int(input("Enter Shift Key: "))
            except ValueError:
                print("Invalid Shift Key!")
                continue

            decrypted = CaesarCipher.decrypt(text, shift)

            print("\nDecrypted Text:")
            print(decrypted)

            save_history("Decryption", text, decrypted, shift)

        elif choice == "3":
            print("\nThank you for using the tool.")
            break

        else:
            print("Invalid Option! Try Again.")


if __name__ == "__main__":
    main()