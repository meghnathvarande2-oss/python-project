
"""
Hangman Word Guessing Game
Python 3 Console Project
"""

import random
from pathlib import Path

MAX_ATTEMPTS = 6

WORD_BANK = [
    "python", "computer", "programming", "keyboard",
    "developer", "function", "variable", "internet",
    "algorithm", "science", "library", "terminal",
    "hangman", "monitor", "software"
]

# ASCII Hangman stages
HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]


def load_words():
    """Load words from words.txt or use the default word bank."""

    word_file = Path(__file__).with_name("words.txt")

    if word_file.exists():
        try:
            words = [
                line.strip().lower()
                for line in word_file.read_text(
                    encoding="utf-8"
                ).splitlines()
                if line.strip().isalpha()
            ]

            if words:
                return words

        except OSError:
            pass

    return WORD_BANK


def display_word(secret_word, correct_guesses):
    """Display guessed letters and hide the remaining letters."""

    return " ".join(
        letter.upper() if letter in correct_guesses else "_"
        for letter in secret_word
    )


def play_game():

    secret_word = random.choice(load_words()).lower()

    correct_guesses = set()
    guessed_letters = set()

    mistakes = 0

    print("\n======================================")
    print("       WELCOME TO HANGMAN!")
    print("======================================")

    print("Guess the hidden word one letter at a time.")
    print(f"You have {MAX_ATTEMPTS} incorrect guesses.")

    while mistakes < MAX_ATTEMPTS:

        print(HANGMAN_STAGES[mistakes])

        print("\nWord:", display_word(secret_word, correct_guesses))

        print("Attempts left:", MAX_ATTEMPTS - mistakes)

        print(
            "Guessed letters:",
            ", ".join(sorted(
                letter.upper() for letter in guessed_letters
            )) if guessed_letters else "None"
        )

        guess = input("\nEnter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue

        if guess in guessed_letters:
            print(
                f"You already guessed '{guess.upper()}'. Try another letter."
            )
            continue

        guessed_letters.add(guess)

        if guess in secret_word:

            correct_guesses.add(guess)

            print(f"Good guess! '{guess.upper()}' is in the word.")

            # Check victory condition
            if all(
                letter in correct_guesses
                for letter in secret_word
            ):

                print(HANGMAN_STAGES[mistakes])

                print("\nWord:", display_word(
                    secret_word, correct_guesses
                ))

                print("\n**************************************")
                print("              YOU WIN!")
                print(f"       The word was: {secret_word.upper()}")
                print("**************************************")

                return

        else:

            mistakes += 1

            print(f"Sorry! '{guess.upper()}' is not in the word.")

    # Defeat condition
    print(HANGMAN_STAGES[MAX_ATTEMPTS])

    print("\n**************************************")
    print("             GAME OVER!")
    print(f"       The word was: {secret_word.upper()}")
    print("**************************************")


def main():
    """Main function to manage replaying the game."""

    while True:

        play_game()

        again = input(
            "\nWould you like to play again? (y/n): "
        ).strip().lower()

        if again not in {"y", "yes"}:

            print("\nThanks for playing Hangman. Goodbye!")
            break


if __name__ == "__main__":
    main()
