LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def askRows() -> str:
    rows = [] # initializing a list to store the rows
    while True:
        row = input("Insert row (empty stops): ")
        if row == '':
            break
        rows.append(row)
    print("In the row asking function.")
    return '\n'.join(rows)

def shiftCharacters(Character:str, Alphabet:str, Shift:int) -> str:
    if Character in Alphabet:
        index = Alphabet.index(Character)
        shifted_index = (index + Shift) % len(Alphabet)
        return Alphabet[shifted_index]
    return Character

def rot13(Content: str) -> str:
    NewContent = ""
    Shift = 13
    for Character in Content:
        if Character in LOWER_ALPHABETS:
            NewContent += shiftCharacters(Character, LOWER_ALPHABETS, Shift)
    return NewContent
def writeFile(Filename, Content) ->None:
    with open(Filename, 'w', encoding='utf-8') as file:
        file.write(Content)
        file.close()

def main() -> None:
    print("Program starting.")
    Rows = askRows()
    print("#### Ciphered text ####")
    CipheredText = rot13(Rows)
    print("Ciphered text")
    print("#### Ciphered text ####")
    Filename = input("Insert filename to save: ")
    writeFile(Filename, CipheredText)
    print("Rows")
    print("Program ending.")
    return None
main()