import random
import logo

# Number of attempts for each difficulty level
EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5


# Function to set attempts based on difficulty chosen by user
def set_difficulty(level_chosen):

    if level_chosen == 'easy':
        return EASY_LEVEL_ATTEMPTS

    elif level_chosen == 'hard':
        return HARD_LEVEL_ATTEMPTS

    else:
        return


# Function to compare guessed number with actual answer
def check_answer(guessed_number, answer, attempts):

    # If guessed number is smaller than actual answer
    if guessed_number < answer:
        print("Your guess is too low.")
        return attempts - 1

    # If guessed number is greater than actual answer
    elif guessed_number > answer:
        print("Your guess is too high.")
        return attempts - 1

    # If guessed number is correct
    else:
        print(f"Your guess is right....The answer was {answer}.")


# Main game function
def game():

    # Display game logo
    print(logo.logo)

    # Introduction message
    print("Let me think of a number between 1 to 50.\n")

    # Computer randomly selects a number
    answer = random.randint(1, 50)

    # User chooses difficulty level
    level = input("Choose level of difficulty.....Type 'easy' or 'hard': ")

    # Set attempts according to chosen difficulty
    attempts = set_difficulty(level)

    # Check for invalid difficulty input
    if attempts != EASY_LEVEL_ATTEMPTS and attempts != HARD_LEVEL_ATTEMPTS:
        print("You have entered wrong difficulty level....Play Again !!")

    guessed_number = 0

    # Loop continues until user guesses the correct number
    while guessed_number != answer:

        # Show remaining attempts
        print(f"You have {attempts} attempts left to guess the number.")

        # Take user input
        guessed_number = int(input("Guess a number :"))

        # Check answer and update attempts
        attempts = check_answer(guessed_number, answer, attempts)

        # If attempts become zero, game ends
        if attempts == 0:
            print("You are out of guesses......You Lose !")
            return

        # If guess is wrong, ask user to try again
        elif guessed_number != answer:
            print("Guess again !")


# Calling the main game function
game()
