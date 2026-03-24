import random


def rock_paper_scissors() -> None:
    #variables tracking player and computer scores
    player_win_count = 0
    computer_win_count = 0

    #list with options for computer/player to select
    options = ["rock", "paper", "scissors"]
    #rock: 0, paper: 1, scissors: 2

    while True:

        print()
        user_choice = input("Choose Rock/Paper/Scissors or Q to quit: ").lower()

        if user_choice == "q":
            break

        if user_choice not in options:
            continue

        random_number = random.randint(0, 2)

        computer_choice = options[random_number]

        print("Computer picked", computer_choice + ".")

        if user_choice == "rock" and computer_choice == "scissors":
            print("You won!")
            player_win_count += 1
            continue

        elif user_choice == "paper" and computer_choice == "rock":
            print("You won!")
            player_win_count += 1
            continue

        elif user_choice == "scissors" and computer_choice == "paper":
            print("You won!")
            player_win_count += 1
            continue

        else:
            print("You lost!")
            computer_win_count += 1

    print("You won", player_win_count, "times.")
    print("The computer won", computer_win_count, "times.")

    print("Goodbye!")

def main() -> None:
    rock_paper_scissors()

if __name__ == "__main__":
    main()
