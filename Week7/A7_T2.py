print("Program starting.")

values = input("Insert comma separated integers: ")
numbers = []

for value in values.split(","):
    try:
        number = int(value)
        numbers.append(number)
    except ValueError:
        print(f'Invalid value: "{value}"')

if len(numbers) == 0:
    print("No values to analyze.")
else:
    total = sum(numbers)

    print(f"There are {len(numbers)} integers in the list.")

    if total % 2 == 0:
        print(f"Sum of the integers is {total} and it's even")
    else:
        print(f"Sum of the integers is {total} and it's odd")

print("Program ending.")