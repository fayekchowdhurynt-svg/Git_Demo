import secrets
import string

def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))

def main():
    print("Random Password Generator")
    print("-" * 30)

    for i in range(5):
        password = generate_password()
        print(f"Password {i + 1}: {password}")

if __name__ == "__main__":
    main()