
import random

def play_game(min_num, max_num, max_attempts):

    number = random.randint(min_num, max_num)
    attempts = 0

    print("\n================================")
    print("       NUMBER GUESSING GAME")
    print("================================")

    print(f"Number Range: {min_num} - {max_num}")
    print(f"Guessing Limit: {max_attempts} attempts")

    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess < min_num or guess > max_num:
            print("Enter a number within the selected range!")
            continue

        attempts += 1

        if guess < number:
            print("Too low! Try a higher number.")

        elif guess > number:
            print("Too high! Try a lower number.")

        else:
            print("\nCongratulations! You won!")
            print("Correct Number:", number)
            print("Attempts Used:", attempts)
            break

    else:
        print("\nGame Over! You have used all your attempts.")
        print("The correct number was:", number)


# Main program
min_num = None
max_num = None
max_attempts = None

while True:

    print("\n================================")
    print("           MAIN MENU")
    print("================================")
    print("1. Start New Game")
    print("2. Restart Game")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:
            min_num = int(input("\nEnter minimum number: "))
            max_num = int(input("Enter maximum number: "))
            max_attempts = int(input("Enter guessing limit: "))

            if min_num >= max_num or max_attempts <= 0:
                print("Invalid settings! Please try again.")
                min_num = None
                continue

            play_game(min_num, max_num, max_attempts)

        except ValueError:
            print("Please enter valid numbers!")
            min_num = None

    elif choice == "2":

        if min_num is None:
            print("\nPlease start a new game first!")
            continue

        print("\n1. Restart with Same Settings")
        print("2. Restart with New Settings")

        restart_choice = input("\nEnter your choice: ")

        if restart_choice == "1":
            print("\nRestarting with previous settings...")
            play_game(min_num, max_num, max_attempts)

        elif restart_choice == "2":
            try:
                new_min = int(input("\nEnter new minimum number: "))
                new_max = int(input("Enter new maximum number: "))
                new_attempts = int(input("Enter new guessing limit: "))

                if new_min >= new_max or new_attempts <= 0:
                    print("Invalid settings!")
                    continue

                min_num = new_min
                max_num = new_max
                max_attempts = new_attempts

                play_game(min_num, max_num, max_attempts)

            except ValueError:
                print("Please enter valid numbers!")

        else:
            print("Invalid restart choice!")

    elif choice == "3":
        print("\nThanks for playing! Goodbye!")
        break

    else:
        print("\nInvalid choice! Please select 1, 2 or 3.")
