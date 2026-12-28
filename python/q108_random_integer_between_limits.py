"""
Question 108 (Easy): Generate a random integer between two limits.
Solution for Python Logic-Building Question Bank
"""

import random


def random_between(low, high, seed=None):
    """Return a random integer between low and high (inclusive)."""
    rng = random.Random(seed)
    return rng.randint(low, high)


if __name__ == "__main__":
    low, high = 1, 100
    result = random_between(low, high, seed=42)
    print(f"Random integer between {low} and {high}: {result}")
