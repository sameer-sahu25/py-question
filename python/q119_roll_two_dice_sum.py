"""
Question 119 (Medium): Roll two dice and print their sum.
Solution for Python Logic-Building Question Bank
"""

import random


def roll_two_dice(seed=42):
    """Return (die1, die2, sum)."""
    rng = random.Random(seed)
    die1 = rng.randint(1, 6)
    die2 = rng.randint(1, 6)
    return die1, die2, die1 + die2


if __name__ == "__main__":
    die1, die2, total = roll_two_dice(seed=42)
    print(f"Die 1: {die1}")
    print(f"Die 2: {die2}")
    print(f"Sum  : {total}")
