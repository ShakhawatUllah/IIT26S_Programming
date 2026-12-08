
import hashlib
import csv
import os

FILENAME = "credentials.txt"
DELIMITER = ";"

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def read_users():
    users = []

    if os.path.exists(FILENAME):
        with open(FILENAME, "r", newline="") as file:
            reader = csv.reader(file, delimiter=DELIMITER)

            for row in reader:
                if len(row) == 3:
                    users.append(row)

    return users

def register():
    print("\nRegister")

    username = input("Insert username: ")
    password = input("Insert password: ")

    users = read_users()

    # Check if username already exists
    for user in users:
        if user[1] == username:
            print("Username already exists!")
            return

    # Create user ID
    user_id = len(users)

    # Hash password
    hashed_password = hash_password(password)

    # Save credentials
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file, delimiter=DELIMITER)
        writer.writerow([user_id, username, hashed_password])

    print("User registration completed!")

def login():
    print("\nLogin")

    username = input("Insert username: ")
    password = input("Insert password: ")

    hashed_password = hash_password(password)

    users = read_users()

    for user in users:
        if user[1] == username and user[2] == hashed_password:
            print("Login successful!")
            user_menu(user)
            return

    print("Invalid username or password!")

def user_menu(user):
    while True:
        print("\nUser options:")
        print("1 -- View profile")
        print("2 -- Change password")
        print("3 -- Logout")

        choice = input("Your choice: ")

        if choice == "1":
            print("\nUser profile:")
            print("User ID:", user[0])
            print("Username:", user[1])

        elif choice == "2":
            print("Password change is not implemented.")

        elif choice == "3":
            print("Logging out.")
            break

        else:
            print("Invalid choice!")

def main():
    print("Program starting.")

    while True:
        print("\nOptions:")
        print("1 -- Login")
        print("2 -- Register")
        print("0 -- Exit")

        choice = input("Your choice: ")

        if choice == "1":
            login()

        elif choice == "2":
            register()

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Invalid choice!")

    print("\nProgram ending.")

main()