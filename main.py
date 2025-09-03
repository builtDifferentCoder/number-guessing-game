import random


def main():
    print("Welcome to the Number Guessing Game!")
    print("I'm  thinking of a number between 1 and 100.")
    print("You have 5 chances to guess the correct number.")
    print("Please select the difficulty level:")
    print("1.Easy(10 chances)")
    print("2.Medium(5 chances)")
    print("3.Hard(3 chances)")
    choice = int(input("Enter your choice:"))
    difficulty_map = {
        1: "Easy",
        2: "Medium",
        3: "Hard"
    }
    difficulty_level = difficulty_map.get(choice)
    print(f"Great you have selected the {difficulty_level} difficulty level.")
    print("Let's start the game!")
    computer_choice = random.randint(1, 100)
    attempts = 0
    max_attempts = 10 if difficulty_level == "Easy" else 5 if difficulty_level == "Medium" else 3 if difficulty_level == "Hard" else 0
    user_choice = int(input("Enter your guess:"))
    while user_choice != computer_choice and attempts < max_attempts:
        attempts += 1
        if user_choice > computer_choice:
            print(f"Incorrect! The number is less than {user_choice}.")
        elif user_choice < computer_choice:
            print(f"Incorrect! The number is greater than {user_choice}.")
        user_choice = int(input("Enter your guess:"))
    if attempts == max_attempts:
        print("Game over you have reached max attempts.")
    if user_choice == computer_choice:
        attempt = "attempt" if attempts == 1 else "attempts"
        print(
            f"Congratulations! You guessed the correct number in {attempts} {attempt}.")


if __name__ == "__main__":
    main()
