import random
import string

print("=" * 40)
print("      RANDOM PASSWORD GENERATOR")
print("=" * 40)

try:
    length = int(input("Enter password length (minimum 4): "))

    if length < 4:
        print("Password length must be at least 4")

    else:
        password = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice("!@#$%^&*")
        ]

        all_chars = (
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        )

        for _ in range(length - 4):
            password.append(random.choice(all_chars))

        random.shuffle(password)

        print("\nGenerated Password:")
        print(''.join(password))

except ValueError:
    print("Invalid input! Please enter a valid number.")