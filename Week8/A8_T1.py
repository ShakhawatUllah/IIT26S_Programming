
import time

def main():
    print("Program starting.")

    pause_duration = 0.1

    while True:
        print("\nOptions:")
        print("1 -- Set pause duration")
        print("2 -- Activate pause")
        print("0 -- Exit")

        choice = int(input("Your choice: "))

        if choice == 1:
            pause_duration = float(
                input("Insert pause duration (s): ")
            )

        elif choice == 2:
            print(f"Pausing for {pause_duration} seconds.")
            time.sleep(pause_duration)
            print("Unpaused.")

        elif choice == 0:
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")

    print("\nProgram ending.")

if __name__ == "__main__":
    main()