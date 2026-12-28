"""
Question 118 (Easy): Simulate one die roll.
Solution for Python Logic-Building Question Bank
"""

import random


def roll(seed=42):
    """Simulate one six-sided die roll."""
    rng = random.Random(seed)
    return rng.randint(1, 6)


if __name__ == "__main__":
    print("Die roll result:", roll(seed=42))
