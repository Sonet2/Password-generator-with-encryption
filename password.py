import random
import string
from cryptography.fernet import Fernet  
import os
import secrets


KEY_FILE = "secret.key"

def load_or_create_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        print("🔑 Key has been created and saved to secret.key")
        print()
    else:
        print("Program is using existing key")
        print()

    with open(KEY_FILE, "rb") as f:
        return f.read()

def has_max_two_consecutive(password):
    for i in range(len(password) - 2):
        if password[i] == password[i+1] == password[i+2]:
            return False
    return True

def generator(length, specials):
    while True:
        password = ""

        for i in range(length - specials):
            password += random.choice(string.ascii_uppercase + string.ascii_lowercase + string.digits)
        special_chars = "!@#$%^&*"
        for i in range(specials):
            password += random.choice(special_chars)

        password_list = list(password)
        random.shuffle(password_list)
        password = ''.join(password_list)

        if has_max_two_consecutive(password):
            return password


key = load_or_create_key()
f = Fernet(key)

while True:
    print("\nWhat you want to do?")
    print("1. Generate a password and encrypt it to the file")
    print("2. Decrypt a password")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")
    match choice:
        case '1':
            print("Password Generator")
            length = int(input("Enter the desired length of the password (minimum 6, maximum 18):"))

            specials = int(input("Enter the number of special characters (minimum 2, maximum 4):"))

            if length < 6 or length > 18:
                print("Invalid password length. Please enter a length between 6 and 18.")
                continue
            elif specials < 2 or specials > 4:
                print("Invalid number of special characters. Please enter a number between 2 and 4.")
                continue
            else:
                password = generator(length, specials)
                print("Generated password:", password,"\n")
                
                with open("secret.key", "wb") as key_file:
                    key_file.write(key)
                
                password_bytes = password.encode('utf-8')
                encrypted = f.encrypt(password_bytes)
                
                with open("password.txt", "wb") as z:
                    z.write(encrypted)
                
                print("Password encrypted and saved to password.txt!")
                
        case '2':   
            encrypted = input("Enter the encrypted password to decrypt: ").encode('utf-8')
            try:
                decrypted = f.decrypt(encrypted)
                print("Decrypted password:", decrypted.decode('utf-8'))
            except Exception as e:
                print(f"Error decrypting: {e}")
        case '3':
            print("Exiting the program.")
            break
        case _:
            print("Invalid choice. Please enter 1, 2, or 3.")

        


    


    
    
