"""
CodeAlpha Python Programming Internship
Project 2: Hangman Game

A text-based word guessing game using only Python's standard library.
"""

import random

WORDS = ["python", "developer", "computer", "program", "keyboard"]
MAX_INCORRECT_GUESSES = 6


def display_word(word, guessed_letters):
    """Return the word with unguessed letters hidden."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_round():
    """Play one round of Hangman."""
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    incorrect_guesses = 0

    print("\n" + "=" * 42)
    print("             CODEALPHA HANGMAN")
    print("=" * 42)
    print("Guess the word one letter at a time.")
    print(f"You can make {MAX_INCORRECT_GUESSES} incorrect guesses.")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print("\nWord:       ", display_word(secret_word, guessed_letters))
        print(f"Incorrect:  {incorrect_guesses}/{MAX_INCORRECT_GUESSES}")
        print("Remaining:  ", MAX_INCORRECT_GUESSES - incorrect_guesses)

        if guessed_letters:
            print("Guessed:    ", ", ".join(sorted(guessed_letters)))

        guess = input("\nEnter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabetic letter.")
            continue

        if guess in guessed_letters:
            print("You have already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! You guessed the word:", secret_word)
                return
        else:
            incorrect_guesses += 1
            print("That letter is not in the word.")

    print("\nGame over! The word was:", secret_word)


def main():
    """Start the game and offer replay."""
    while True:
        play_round()
        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            print("\nThanks for playing CodeAlpha Hangman!")
            break


if __name__ == "__main__":
    main()
