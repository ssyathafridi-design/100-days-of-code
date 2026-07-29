import random
import string

print("===================================")
print("      PASSWORD GENERATOR")
print("===================================")
print("1. Create Your Own Password")
print("2. Generate Strong Password")

choice = input("\nEnter your choice (1/2): ")

if choice == "1":
    password = input("\nEnter your own password: ")

    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    print("\nYour Password :", password)

    if strength == 5:
        print("Strength : Very Strong 💪")
    elif strength >= 4:
        print("Strength : Strong ✅")
    elif strength >= 3:
        print("Strength : Medium ⚠️")
    else:
        print("Strength : Weak ❌")

elif choice == "2":
    length = int(input("\nEnter password length: "))

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = "".join(random.choice(characters) for _ in range(length))

    print("\nGenerated Password:")
    print(password)

else:
    print("\nInvalid Choice!")
