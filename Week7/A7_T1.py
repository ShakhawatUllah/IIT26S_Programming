print("Program starting.")
print("Collect positive integers.")

numbers = []

while True:
    number = int(input("Insert positive integer(negative stops): "))

    if number < 0:
        break
    elif number > 0:
        numbers.append(number)

print("Stopped collecting positive integers.")

if len(numbers) == 0:
    print("No integers to display.")
else:
    print(f"Displaying {len(numbers)} integers:")

    for i in range(len(numbers)):
        print(f"- Index {i} => Ordinal {i + 1} => Integer {numbers[i]}")

print("Program ending.")