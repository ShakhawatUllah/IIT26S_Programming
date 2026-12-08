
import string

alphabet = string.ascii_uppercase

def load_config(filename):
    rotors = []
    reflector = ""

    with open(filename, "r") as file:
        for line in file:
            if ":" not in line:
                continue

            name, value = line.strip().split(":", 1)
            name = name.strip().lower()
            value = value.strip().upper()

            if name.startswith("rotor"):
                rotors.append(value)

            elif name == "reflector":
                reflector = value

    if len(rotors) != 3:
        raise ValueError("Configuration must contain 3 rotors.")

    if len(reflector) != 26:
        raise ValueError("Reflector must contain 26 letters.")

    for rotor in rotors:
        if len(rotor) != 26:
            raise ValueError("Each rotor must contain 26 letters.")

    return rotors, reflector

def rotate_positions(positions):
    positions[0] += 1

    if positions[0] == 26:
        positions[0] = 0
        positions[1] += 1

        if positions[1] == 26:
            positions[1] = 0
            positions[2] += 1

            if positions[2] == 26:
                positions[2] = 0

def forward_pass(letter, rotors, positions):

    for i in range(3):
        offset = positions[i]

        index = alphabet.index(letter)
        shifted_index = (index + offset) % 26

        scrambled_letter = rotors[i][shifted_index]

        new_index = alphabet.index(scrambled_letter)
        letter = alphabet[(new_index - offset) % 26]

    return letter

def reverse_pass(letter, rotors, positions):

    for i in range(2, -1, -1):
        offset = positions[i]

        index = alphabet.index(letter)
        shifted_index = (index + offset) % 26

        scrambled_letter = alphabet[shifted_index]

        rotor_index = rotors[i].index(scrambled_letter)

        letter = alphabet[(rotor_index - offset) % 26]

    return letter

def encrypt_character(letter, rotors, reflector, positions):

    rotate_positions(positions)

    letter = forward_pass(letter, rotors, positions)

    index = alphabet.index(letter)
    letter = reflector[index]

    letter = reverse_pass(letter, rotors, positions)

    return letter

print("Program starting.")

try:
    filename = input("Insert config(filename): ")

    rotors, reflector = load_config(filename)

    plug = input("Insert plugs (y/n)?: ").lower()

    if plug == "y":
        print("No extra plugs inserted.")
    else:
        print("No extra plugs inserted.")

    print("Enigma initialized.")

    while True:

        row = input("\nInsert row (empty stops): ")

        if row == "":
            break

        positions = [0, 0, 0]
        converted_row = ""

        for character in row.upper():

            if character not in alphabet:
                converted_row += character
                continue

            encrypted = encrypt_character(
                character,
                rotors,
                reflector,
                positions
            )

            print(
                f'Character "{character}" illuminated as "{encrypted}"'
            )

            converted_row += encrypted

        print(f'Converted row - "{converted_row}"')

    print("\nEnigma closing.")

except FileNotFoundError:
    print("Configuration file not found.")

except ValueError as error:
    print("Configuration error:", error)

print("Program ending.")