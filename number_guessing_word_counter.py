"""A number guessing game and text-file word frequency counter."""

import random
import re
from collections import Counter
from pathlib import Path


def get_guess():
    """Keep asking until the user enters an integer from 1 to 100."""
    while True:
        try:
            guess = int(input("Your guess (1-100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= guess <= 100:
            return guess
        print("Your guess must be between 1 and 100.")


def play_game():
    """Run one round and award points based on the number of attempts."""
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\nI'm thinking of a number between 1 and 100.")
    while True:
        guess = get_guess()
        attempts += 1

        if guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print(f"Correct! You guessed it in {attempts} attempts.")
            print(f"Your score: {score}")
            return


def read_text_file():
    """Ask for a text file path until a readable UTF-8 file is provided."""
    while True:
        file_name = input("Enter the path to a UTF-8 text file: ").strip()
        try:
            return Path(file_name).read_text(encoding="utf-8")
        except FileNotFoundError:
            print("File not found. Check the path and try again.")
        except IsADirectoryError:
            print("That path is a folder. Enter a text file path.")
        except (UnicodeDecodeError, OSError) as error:
            print(f"Could not read that file: {error}")


def count_words():
    """Print each word's frequency in a text file."""
    text = read_text_file()
    words = re.findall(r"\b[\w']+\b", text.casefold())
    frequencies = Counter(words)

    if not frequencies:
        print("The file contains no words.")
        return

    print(f"\nTotal words: {sum(frequencies.values())}")
    print("Word frequencies:")
    for word, frequency in sorted(
        frequencies.items(), key=lambda item: (-item[1], item[0])
    ):
        print(f"{word}: {frequency}")


def main():
    """Display the game and word-counter menu."""
    while True:
        print("\n=== Number Guessing Game & Word Counter ===")
        print("1. Play the number guessing game")
        print("2. Count words in a text file")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            count_words()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please choose a valid option from 1 to 3.")


if __name__ == "__main__":
    main()
