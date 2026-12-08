
import Calculator

def showOptions():
    print("\nOptions:")
    print("1 -- Add")
    print("2 -- Subtract")
    print("3 -- Multiply")
    print("4 -- Divide")
    print("0 -- Exit")

def askChoice() -> int:
    return int(input("Your choice: "))

def askValue(PPrompt: str) -> float:
    return float(input(PPrompt))

def main():
    print("Program starting.")

    while True:
        showOptions()

        choice = askChoice()

        if choice == 1:
            first = askValue("Insert first addend value: ")
            second = askValue("Insert second addend value: ")

            result = Calculator.add(first, second)
            print(f"{first} + {second} = {result}")

        elif choice == 2:
            first = askValue("Insert minuend value: ")
            second = askValue("Insert subtrahend value: ")

            result = Calculator.subtract(first, second)
            print(f"{first} - {second} = {result}")

        elif choice == 3:
            first = askValue("Insert multiplicand value: ")
            second = askValue("Insert multiplier value: ")

            result = Calculator.multiply(first, second)
            print(f"{first} * {second} = {result}")

        elif choice == 4:
            first = askValue("Insert dividend value: ")
            second = askValue("Insert divisor value: ")

            if second == 0:
                print("Cannot divide by zero.")
            else:
                result = Calculator.divide(first, second)
                print(f"{first} / {second} = {result}")

        elif choice == 0:
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")

    print("\nProgram ending.")

if __name__ == "__main__":
    main()