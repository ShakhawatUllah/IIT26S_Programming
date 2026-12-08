from datetime import datetime

from timeLib import readTimestamps, calculateYears, calculateMonths, calculateWeekdays


def showOptions() -> None:
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None


def main() -> None:
    Timestamps: list[datetime] = []
    print("Program starting.")
    Filename = input("Insert filename: ")
    readTimestamps(Filename, Timestamps)
    while True:
        showOptions()
        Choice = input("Your choice: ")
        if Choice == "1":
            Year = int(input("Insert year: "))
            Amount = calculateYears(Year, Timestamps)
            print(f"Amount of timestamps during year '{Year}' is {Amount}")
        elif Choice == "2":
            Month = input("Insert month: ")
            Amount = calculateMonths(Month, Timestamps)
            print(f"Amount of timestamps during month '{Month}' is {Amount}")
        elif Choice == "3":
            Weekday = input("Insert weekday: ")
            Amount = calculateWeekdays(Weekday, Timestamps)
            print(f"Amount of timestamps during weekday '{Weekday}' is {Amount}")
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