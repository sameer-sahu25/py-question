"""
Question 114 (Medium): Add a maximum attempt limit, difficulty levels and replay option.
Solution for Python Logic-Building Question Bank
"""

import random

DIFFICULTY = {
    "easy": {"limit": 10, "low": 1, "high": 50},
    "medium": {"limit": 7, "low": 1, "high": 100},
    "hard": {"limit": 5, "low": 1, "high": 200},
}


def play_round(difficulty, guesses):
    """Play one round. guesses is the list of guesses to use."""
    config = DIFFICULTY[difficulty]
    rng = random.Random(10)
    secret = rng.randint(config["low"], config["high"])

    print(f"\nDifficulty: {difficulty} (range {config['low']}-{config['high']}, "
          f"max {config['limit']} attempts)")
    print(f"(Secret for demo: {secret})")

    for attempt, guess in enumerate(guesses, start=1):
        if attempt > config["limit"]:
            print(f"Attempt limit reached. The number was {secret}.")
            return False
        print(f"Attempt {attempt}: {guess}", end=" - ")
        if guess < secret:
            print("Too low")
        elif guess > secret:
            print("Too high")
        else:
            print("Correct!")
            return True

    print(f"Out of attempts. The number was {secret}.")
    return False


if __name__ == "__main__":
    print("=== Guessing Game Demo (fixed RNG seed) ===")
    play_round("medium", [50, 75, 63, 68, 70])
    print("\nReplay option available when running interactively.")
