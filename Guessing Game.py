import random


def generate_random_number(level):
    if level == 'e':
        return random.randint(1, 10)
    elif level == 'm':
        return random.randint(1, 50)
    elif level == 'h':
        return random.randint(1, 100)


def get_level():
    while True:
        level = input("Enter level (e = easy, m = medium, h = hard): ").strip().lower()
        if level in ['e', 'm', 'h']:
            return level
        else:
            print("Invalid choice! Please enter e, m, or h.")


def get_number_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def guess():
    print("\nWelcome to the Number Guessing Game!")

    while True:
        level = get_level()
        random_num = generate_random_number(level)

        if level == 'e':
            max_range = 10
        elif level == 'm':
            max_range = 50
        else:
            max_range = 100

        print(f"\nComputer chose a number between 1 and {max_range}")
        attempts = 0

        while True:
            user_input = get_number_input("Enter your guess: ")

            if user_input < 1 or user_input > max_range:
                print(f"Please enter a number between 1 and {max_range}")
                continue

            attempts += 1

            if user_input == random_num:
                print(f"You got it in {attempts} attempts!")
                break
            elif user_input > random_num:
                print("Choose a smaller number.")
            else:
                print("Choose a larger number.")

        replay = input("\nDo you want to play again? (y/n): ").strip().lower()
        if replay != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    guess()