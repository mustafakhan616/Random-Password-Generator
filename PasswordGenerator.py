import string
import random
import os
import json

file_name = "passwords.json"

# Load existing data
if os.path.exists(file_name):
    with open(file_name, "r") as json_file:
        password_data = json.load(json_file)
else:
    password_data = {}


def generate_password(length):
    if length < 8:
        print("Password length is too short, it should be at least 8 characters")
        return None

    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    password = [
        random.choice(string.ascii_uppercase),
        random.choice(numbers),
        random.choice(symbols)
    ]

    all_chars = letters + numbers + symbols
    while len(password) < length:
        password.append(random.choice(all_chars))

    random.shuffle(password)
    return "".join(password)


print("Simple Password Generator")
user_name = input("Enter your Username: ").strip()

if user_name not in password_data:
    password_data[user_name] = []

while True:
    try:
        length = int(input("Enter your password length: "))
    except ValueError:
        print("Password length must be an integer")
        continue

    password = generate_password(length)
    if password:
        print("Generated password: " + password)
        password_data[user_name].append(password)

    cont = input("Do you want to generate another password? (y/n): ").lower()
    if cont != "y":
        break

with open(file_name, "w") as json_file:
    json.dump(password_data, json_file, indent=4)

print(f"Passwords generated for {user_name} have been saved. Goodbye!")
