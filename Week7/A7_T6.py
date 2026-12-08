import random

random.seed(1234)

print("Program starting.")
print("Welcome to the rock-paper-scissors game!")

player_name = input("Insert player name: ")

print(f"Welcome {player_name}!")
print("Your opponent is RPS-3PO.")
print("Game starts...")

while True:

    print("\nOptions:")
    print("1 -- Rock")
    print("2 -- Paper")
    print("3 -- Scissors")
    print("0 -- Quit game")

    choice = input("Your choice: ")

    if choice == "0":
        print("Thanks for playing!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice. Try again.")
        continue

    bot_choice = random.randint(1, 3)

    choices = {
        1: "rock",
        2: "paper",
        3: "scissors"
    }

    player = choices[int(choice)]
    bot = choices[bot_choice]

    print("Rock! Paper! Scissors! Shoot!\n")

    print("#" * 25)
    print(f"{player_name} chose {player}.")
    print("     Rock Paper Scissors")
    print(f"RPS-3PO chose {bot}.")
    print("#" * 25)

    if player == bot:
        print(f"Draw! Both players chose {player}.")

    elif (
        (player == "rock" and bot == "scissors")
        or (player == "paper" and bot == "rock")
        or (player == "scissors" and bot == "paper")
    ):
        print(f"{player_name} wins!")
        print(f"{player} beats {bot}.")

    else:
        print("RPS-3PO wins!")
        print(f"{bot} beats {player}.")

print("Program ending.")