import string


def main():
    print("Welcome to Encryption | Decryption Program!")
    saved_message = ""
    while True:
        print("\n--- Main Menu ---")
        print("[1] Encrypt a message")
        print("[2] Decrypt a message")
        print("[3] Brute-force decryption")
        print("[0] Exit")
        try:
            command = int(input("Command: "))
        except ValueError:
            print("[-] Error: Please enter a number between 0 and 3.")
            continue

        if command == 1:
            saved_message = encryption()
            print("\n[+] Your encrypted message: " + saved_message + "\n")
        elif command == 2:
            saved_message = decryption(saved_message)
            if saved_message == "":
                print("[-] Error: Your message was not decrypted!")
            else:
                print("\n[+] Your decrypted message: " + saved_message + "\n")
        elif command == 3:
            saved_message = brute_force_decryption(saved_message)
            if saved_message == "":
                print("[-] Error: Your message was not decrypted!")
        elif command == 0:
            print("Exiting...")
            break
        else:
            print("[-] There is no such command!\n")


def encryption():
    message = input("\nWrite your message: ")

    while True:
        try:
            key = int(input("Write the key: "))
            break
        except ValueError:
            print("You have to write the number!")
            continue

    encrypted_message = ""
    for i in message:
        if i in string.ascii_uppercase:
            current_index = string.ascii_uppercase.find(i)
            new_index = (current_index + key) % len(string.ascii_uppercase)
            new_char = string.ascii_uppercase[new_index]
            encrypted_message = encrypted_message + new_char
        elif i in string.ascii_lowercase:
            current_index = string.ascii_lowercase.find(i)
            new_index = (current_index + key) % len(string.ascii_lowercase)
            new_char = string.ascii_lowercase[new_index]
            encrypted_message = encrypted_message + new_char
        else:
            encrypted_message = encrypted_message + i

    return encrypted_message


def decryption(text_to_decrypt):
    while True:
        print("\n[1] Decrypt new message\n[2] Decrypt previously saved message\n[0] Cancel")
        try:
            command = int(input("\nCommand: "))
        except ValueError:
            print("[-] Error: Invalid input.")
            continue

        if command == 1:
            message = input("\nWrite your encrypted message: ")
            break
        elif command == 2:
            if text_to_decrypt == "":
                print("[-] There is no encrypted message!")
                continue
            else:
                message = text_to_decrypt
                break
        elif command == 0:
            return text_to_decrypt
        else:
            print("[-] There is no such command!\n")

    while True:
        try:
            key = int(input("Enter the key: "))
            break
        except ValueError:
            print("[-] Error: The key must be an integer.")
            continue

    decrypted_message = ""
    for i in message:
        if i in string.ascii_uppercase:
            current_index = string.ascii_uppercase.find(i)
            new_index = (current_index - key) % len(string.ascii_uppercase)
            new_char = string.ascii_uppercase[new_index]
            decrypted_message = decrypted_message + new_char
        elif i in string.ascii_lowercase:
            current_index = string.ascii_lowercase.find(i)
            new_index = (current_index - key) % len(string.ascii_lowercase)
            new_char = string.ascii_lowercase[new_index]
            decrypted_message = decrypted_message + new_char
        else:
            decrypted_message = decrypted_message + i

    return decrypted_message


def brute_force_decryption(text_to_decrypt):
    print("\n--- Brute-force Mode ---")
    while True:
        print("\n[1] Brute-force new message\n[2] Brute-force previously saved message\n[0] Cancel")
        try:
            command = int(input("\nCommand: "))
        except ValueError:
            print("[-] Error: Invalid input.")
            continue

        if command == 1:
            message = input("\nWrite your encrypted message: ")
            break
        elif command == 2:
            if text_to_decrypt == "":
                print("[-] There is no encrypted message!\n")
                continue
            else:
                message = text_to_decrypt
                break
        elif command == 0:
            return text_to_decrypt
        else:
            print("There is no such command!\n")

    key = 1
    decrypted_message = ""
    while key <= 26:
        for i in message:
            if i in string.ascii_uppercase:
                current_index = string.ascii_uppercase.find(i)
                new_index = (current_index - key) % len(string.ascii_uppercase)
                new_char = string.ascii_uppercase[new_index]
                decrypted_message = decrypted_message + new_char
            elif i in string.ascii_lowercase:
                current_index = string.ascii_lowercase.find(i)
                new_index = (current_index - key) % len(string.ascii_lowercase)
                new_char = string.ascii_lowercase[new_index]
                decrypted_message = decrypted_message + new_char
            else:
                decrypted_message = decrypted_message + i
        print(f"Key {key}: {decrypted_message}")
        decrypted_message = ""
        key = key + 1
    return text_to_decrypt


if __name__ == "__main__":
    main()
