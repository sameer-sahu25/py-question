"""
Question 166 (Medium): Detect matching symbols and calculate a simple score.

Solution for Python Logic-Building Question Bank
"""

import random

SYMBOLS = ["cherry", "lemon", "bell", "star", "seven"]


def spin():
    return [random.choice(SYMBOLS) for _ in range(3)]


def score_spin(spin_result):
    """Score: 3 of a kind = 100, 2 of a kind = 25, otherwise 0."""
    unique = set(spin_result)
    if len(unique) == 1:
        return 100
    if len(unique) == 2:
        return 25
    return 0


if __name__ == "__main__":
    random.seed(7)
    for _ in range(5):
        result = spin()
        print(f"Spin {result} -> score {score_spin(result)}")
