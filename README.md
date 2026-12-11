# Hangman Game

A command-line Hangman game developed in Python as part of the CodeAlpha Python Programming Internship.

## Features
- Randomly selects a word from a predefined word list.
- Lets the player guess one letter at a time.
- Allows up to six incorrect guesses.
- Validates input and rejects non-letter or multi-character entries.
- Prevents repeated guesses.
- Displays revealed letters and remaining attempts.
- Offers the option to play another round.

## Technologies Used
- Python 3
- Python standard library: `random`

## How to Run
1. Install Python 3.
2. Open a terminal in this folder.
3. Run `python main.py` (or `py main.py` on some Windows installations).

## How to Play
Enter one alphabetic letter when prompted. Correct guesses reveal letters in the hidden word. You win by revealing the complete word before using all six incorrect guesses.

## Project Structure
```text
Hangman_Game/
├── main.py
└── README.md
```
