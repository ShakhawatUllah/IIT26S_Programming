def decipher(PText):
    Result = ""

    for Char in PText:
        if "a" <= Char <= "z":
            Result += chr((ord(Char) - ord("a") + 13) % 26 + ord("a"))
        elif "A" <= Char <= "Z":
            Result += chr((ord(Char) - ord("A") + 13) % 26 + ord("A"))
        else:
            Result += Char

    return Result


def main():
    print("Travel starting.")

    Places = ["home", "Galba's palace", "Otho's palace",
              "Vitellius' palace", "Vespasian's palace"]

    File = open("player_progress.txt", "r", encoding="utf-8")
    File.readline()
    Progress = ""

    for Line in File:
        if Line.strip() != "":
            Progress = Line.strip()

    File.close()

    Parts = Progress.split(";")
    Current = int(Parts[0])

    print(f"Currently at {Places[Current]}.")

    if Current == 4:
        print("Travel ending.")
        return None

    Next = int(Parts[1])
    Password = Parts[2]
    PlainPassword = decipher(Password)

    print(f"Travelling to {Places[Next]}...")
    print(f"...Arriving to the {Places[Next]}.")
    print("Passing the guard at the entrance.")
    print(f'"{PlainPassword.capitalize()}!"')

    print("Looking for the message in the palace...")

    Filename = str(Next) + "_" + Password + ".gkg"

    File = open(Filename, "r", encoding="utf-8")
    NewProgress = File.readline().strip()
    Message = File.read()
    File.close()

    print("Ah, there it is! Seems cryptic.")

    File = open("player_progress.txt", "a", encoding="utf-8")
    File.write(NewProgress + "\n")
    File.close()

    print("[Game] Progress autosaved!")
    print("Deciphering Emperor's message...")

    PlainMessage = decipher(Message)
    Output = str(Next) + "-" + PlainPassword + ".txt"

    File = open(Output, "w", encoding="utf-8")
    File.write(PlainMessage)
    File.close()

    print("Looks like I've got now the plain version copy of the Emperor's message.")
    print("Time to leave...")
    print("Travel ending.")
    return None


main()