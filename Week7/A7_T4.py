WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturnday", "Sunday"
)


def readFile(PFilename, PRows):
    print(f'Reading file "{PFilename}".')
    PRows.clear()

    with open(PFilename, "r", encoding="utf-8-sig") as file:
        next(file, None)

        for line in file:
            row = line.strip()

            if row:
                PRows.append(row)


def analyseTimestamps(PRows, PResults):
    print("Analysing timestamps.")

    counts = [0, 0, 0, 0, 0, 0, 0]

    for row in PRows:
        for i in range(len(WEEKDAYS)):
            if row.startswith(WEEKDAYS[i]):
                counts[i] += 1
            elif i == 5 and row.startswith("Saturday"):
                counts[i] += 1

    PResults.append("### Timestamp analysis ###")

    for i in range(len(WEEKDAYS)):
        PResults.append(f" - {WEEKDAYS[i]} {counts[i]} stamps")

    PResults.append("### Timestamp analysis ###")


def displayResults(PResults):
    print("Displaying results.")

    for result in PResults:
        print(result)


def main():
    print("Program starting.")

    rows = []
    results = []

    filename = input("Insert filename: ")

    readFile(filename, rows)
    analyseTimestamps(rows, results)
    displayResults(results)

    rows.clear()
    results.clear()

    print("Program ending.")


main()