
import string
import secrets


def generate_password(length):

    # Characters that can be used in the password
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    all_characters = lowercase + uppercase + digits + symbols

    # Pick one character from each group
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    # Add more random characters until the required length is reached
    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Mix the characters so their order is unpredictable
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


def main():

    print("=" * 40)
    print("         PASSWORD GENERATOR")
    print("=" * 40)

    while True:
        try:
            length = int(input("\nEnter password length (4-128): "))

            if length < 4 or length > 128:
                print("Please enter a length between 4 and 128.")
                continue

            password = generate_password(length)

            print("\nYour generated password is:", password)

        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        choice = input("\nWould you like to generate another password? (yes/no): ")
        
        if choice.strip().lower() not in ["yes", "y"]:
            print("\nThank you for using Password Generator!")
            break


if __name__ == "__main__":
    main()
