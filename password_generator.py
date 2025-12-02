import random
import string


def generate_password():
    print("\n--- PASSWORD GENERATOR ---")

    length = int(input("Enter password length: "))

    print("Include which character types?")
    include_lower = input("Lowercase (y/n): ").lower() == "y"
    include_upper = input("Uppercase (y/n): ").lower() == "y"
    include_numbers = input("Numbers (y/n): ").lower() == "y"
    include_symbols = input("Symbols (y/n): ").lower() == "y"

    characters = ""

    if include_lower:
        characters += string.ascii_lowercase
    if include_upper:
        characters += string.ascii_uppercase
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation

    if not characters:
        print("You must choose at least one character type!\n")
        return

    password = "".join(random.choice(characters) for _ in range(length))

    print(f"\nGenerated Password: {password}\n")


def main():
    while True:
        print("=== PASSWORD GENERATOR ===")
        print("1. Generate Password")
        print("2. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            generate_password()
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")


main()
