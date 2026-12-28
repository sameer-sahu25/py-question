"""
Question 109 (Easy): Simulate a six-sided die roll.
Solution for Python Logic-Building Question Bank
"""

import random


def roll_die(seed=None):
    """Return a random value between 1 and 6."""
    rng = random.Random(seed)
    return rng.randint(1, 6)


if __name__ == "__main__":
    print("Six-sided die roll:", roll_die(seed=7))
