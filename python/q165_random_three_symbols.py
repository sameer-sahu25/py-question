"""
Question 165 (Easy): Generate three random symbols.

Solution for Python Logic-Building Question Bank
"""

import random

SYMBOLS = ["cherry", "lemon", "bell", "star", "seven"]


def spin():
    """Return three random symbols."""
    return [random.choice(SYMBOLS) for _ in range(3)]


if __name__ == "__main__":
    random.seed(42)  # fixed seed for reproducible demo
    for _ in range(3):
        print("Spin:", spin())
