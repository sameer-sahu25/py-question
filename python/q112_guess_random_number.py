"""
Question 112 (Easy): Generate a random number and let the user guess it.
Solution for Python Logic-Building Question Bank
"""

import random


def play(secret, guesses=None):
    """Simple guessing game. If guesses is None, read from input."""
    if guesses is None:
        guess = int(input("Guess a number between 1 and 10: "))
    else:
        guess = guesses
        print(f"Guess a number between 1 and 10: {guess}")

    if guess == secret:
        return f"Correct! The number was {secret}."
    return f"Wrong. The number was {secret}."


if __name__ == "__main__":
    rng = random.Random(1)
    secret = rng.randint(1, 10)
    print("=== Guessing Game Demo (fixed seed) ===")
    print(play(secret, guesses=7))
