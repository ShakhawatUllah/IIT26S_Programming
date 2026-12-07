
import codecs
import os

# ROT13 encryption/decryption function
def rot13(text):
    return codecs.decode(text, "rot_13")


# Palace names
locations = {
    0: "home",
    1: "Galba's palace",
    2: "Otho's palace",
    3: "Vitellius' palace",
    4: "Vespasian's palace"
}

progress_file = "player_progress.txt"


# Create progress file if it does not exist
if not os.path.exists(progress_file):
    with open(progress_file, "w") as file:
        file.write("current_location;next_location;passphrase\n")
        file.write("0;1;qvfpcvyvar\n")


print("Travel starting.")


# Read the last progress row
with open(progress_file, "r") as file:
    lines = file.readlines()

last_line = lines[-1].strip()
current_id, next_id, encrypted_passphrase = last_line.split(";")

current_id = int(current_id)
next_id = int(next_id)

# Decrypt passphrase
passphrase = rot13(encrypted_passphrase)


# Check whether all destinations have been visited
if next_id > 4:
    print("All emperor messages have been collected!")
    print("Travel completed.")

else:
    # Display current location
    print(f"Currently at {locations[current_id]}.")

    # Travel to next location
    destination = locations[next_id]

    print(f"Travelling to {destination}...")
    print(f"...Arriving at the {destination}.")

    # Enter the palace
    print("Passing the guard at the entrance.")
    print(f'"{passphrase}!"')

    print("Looking for the message in the palace...")

    # Find encrypted message file
    message_filename = f"{next_id}_{passphrase}.gkg"

    try:
        with open(message_filename, "r") as file:
            encrypted_message = file.readlines()

        print("Ah, there it is! Seems cryptic.")

        # Decrypt the message
        print("Deciphering Emperor's message...")

        decrypted_message = []

        for line in encrypted_message:
            decrypted_message.append(rot13(line))

        # Save the plain message
        plain_message = "".join(decrypted_message)

        output_filename = f"{next_id}-{passphrase}.txt"

        with open(output_filename, "w") as file:
            file.write(plain_message)

        print("[Game] Progress autosaved!")
        print("Looks like I've got now the plain version copy of the Emperor's message.")

        # Append the encrypted first line to progress file
        with open(progress_file, "a") as file:
            file.write(
                f"{next_id};{next_id + 1};{encrypted_passphrase}\n"
            )

        print("Time to leave...")
        print("Travel ending.")

    except FileNotFoundError:
        print(f"Error: Cannot find {message_filename}.")
        print("Please check the filename and passphrase.")

