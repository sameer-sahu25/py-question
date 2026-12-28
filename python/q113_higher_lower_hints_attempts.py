"""
Question 113 (Medium): Give higher/lower hints and count attempts.
Solution for Python Logic-Building Question Bank
"""

import random


def play(secret, guesses):
    """Guessing game with higher/lower hints. Returns number of attempts."""
    attempts = 0
    for guess in guesses:
        attempts += 1
        print(f"Attempt {attempts}: guessed {guess}")
        if guess < secret:
            print("  Too low! Try higher.")
        elif guess > secret:
            print("  Too high! Try lower.")
        else:
            print("  Correct!")
            return attempts
    print(f"  Out of guesses. The number was {secret}.")
    return attempts


if __name__ == "__main__":
    rng = random.Random(3)
    secret = rng.randint(1, 100)
    guesses = [50, 75, 63, 68, 70]

    print(f"(Secret number for demo: {secret})")
    attempts = play(secret, guesses)
    print(f"\nTotal attempts: {attempts}")
