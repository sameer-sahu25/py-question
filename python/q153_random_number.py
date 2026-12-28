"""
Question 153 (Easy)
Import random and generate a random number.
Solution for Python Logic-Building Question Bank
"""

import random


def random_number(low, high):
    """Return a random integer between low and high (inclusive)."""
    return random.randint(low, high)


def random_float():
    """Return a random float between 0 and 1."""
    return random.random()


if __name__ == "__main__":
    # Non-interactive demo (deterministic seed for reproducible output)
    random.seed(42)
    print("Random integers between 1 and 100:")
    for _ in range(5):
        print(f"  {random_number(1, 100)}")
    print(f"Random float in [0, 1): {random_float():.4f}")
