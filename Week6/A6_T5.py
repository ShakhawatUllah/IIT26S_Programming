SEPARATOR = ";"

def readValues(filename: str) -> str:
    values = ""

    with open(filename, "r") as file:
        for line in file:
            value = line.strip()
            values += value + SEPARATOR

    return values[:-1]


def analyseNumbers(values: str) -> str:
    numbers = values.split(SEPARATOR)

    count = len(numbers)
    total = 0
    greatest = 0

    for value in numbers:
        number = int(value)
        total += number

        if number > greatest:
            greatest = number

    average = total / count

    results = str(count) + SEPARATOR
    results += str(total) + SEPARATOR
    results += str(greatest) + SEPARATOR
    results += "{:.2f}".format(average)

    return results


def displayResults(filename: str, results: str):
    print("#### Number analysis - START ####")
    print(f'File "{filename}" results:')
    print("Count;Sum;Greatest;Average")
    print(results)
    print()
    print("#### Number analysis - END ####")


def main():
    print("Program starting.")

    filename = input("Insert filename: ")

    values = readValues(filename)
    results = analyseNumbers(values)

    displayResults(filename, results)

    print("Program ending.")


main()