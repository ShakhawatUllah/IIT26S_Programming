def showOptions() -> None:
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None


def readValues(PFilename: str, PValues: list[float]) -> None:
    PValues.clear()
    with open(PFilename, "r", encoding="utf-8") as File:
        for Row in File:
            if Row.strip() == "":  # skip empty rows
                continue
            PValues.append(float(Row.strip()))
    return None


def calculateSum(PValues: list[float]) -> float:
    return round(sum(PValues), 1)


def calculateAverage(PValues: list[float]) -> float:
    if len(PValues) == 0:
        return 0.0
    return round(sum(PValues) / len(PValues), 1)


def main() -> None:
    Values: list[float] = []
    print("Program starting.")
    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            Filename = input("Insert filename: ")
            readValues(Filename, Values)
        elif Choice == "2":
            print(f"Amount of values {len(Values)}")
        elif Choice == "3":
            print(f"Sum of values {calculateSum(Values)}")
        elif Choice == "4":
            print(f"Average of values {calculateAverage(Values)}")
        elif Choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option.")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()