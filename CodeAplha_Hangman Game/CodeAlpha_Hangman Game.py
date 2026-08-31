import random

# ---------------------------------------------------------
# Hangman Game
# A simple text-based word guessing game built using Python.
# The player guesses one letter at a time to reveal the
# hidden word before running out of six incorrect attempts.
# ---------------------------------------------------------

# Predefined list of fifteen words for the game
WORDS = [
    "python",
    "computer",
    "program",
    "keyboard",
    "developer",
    "internet",
    "software",
    "hardware",
    "variable",
    "function",
    "database",
    "algorithm",
    "compiler",
    "debugging",
    "network"
]

# Maximum number of incorrect guesses allowed
MAX_ATTEMPTS = 6


def display_word(secret_word, guessed_letters):
    """
    Returns the current state of the hidden word.
    Guessed letters are displayed, while remaining
    letters are represented using underscores.
    """
    display = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    return display.strip()


def play_game():
    """
    Runs the Hangman game by selecting a random word,
    accepting user guesses, validating input, and
    checking the win or lose conditions.
    """

    # Randomly choose one word from the list
    secret_word = random.choice(WORDS)

    guessed_letters = []
    wrong_attempts = 0

    print("=" * 50)
    print("            WELCOME TO HANGMAN GAME")
    print("=" * 50)
    print(f"You have {MAX_ATTEMPTS} incorrect guesses.")
    print("Guess the hidden word one letter at a time.\n")

    while True:

        # Display the current word status
        print("\nWord :", display_word(secret_word, guessed_letters))
        print(
            "Guessed Letters :",
            " ".join(sorted(guessed_letters)) if guessed_letters else "None"
        )
        print(f"Remaining Attempts : {MAX_ATTEMPTS - wrong_attempts}")

        # Take input from the player
        guess = input("\nEnter a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        # Check for duplicate guesses
        if guess in guessed_letters:
            print("You have already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Check if the guessed letter exists
        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_attempts += 1
            print("Incorrect guess!")

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\n" + "=" * 50)
            print("Congratulations! You guessed the word.")
            print(f"The hidden word was: {secret_word.upper()}")
            print("Thank you for playing the Hangman Game.")
            print("=" * 50)
            break

        # Check losing condition
        if wrong_attempts == MAX_ATTEMPTS:
            print("\n" + "=" * 50)
            print("Game Over!")
            print(f"The correct word was: {secret_word.upper()}")
            print("Better luck next time. Keep practicing!")
            print("=" * 50)
            break




# ---------------------------------------------------------
# Program starts here
# ---------------------------------------------------------
if __name__ == "__main__":
    play_game()
