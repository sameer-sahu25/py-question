"""
Question 152 (Easy)
Import math and calculate a square root.
Solution for Python Logic-Building Question Bank
"""

import math


def square_root(number):
    """Return the square root of a non-negative number."""
    if number < 0:
        raise ValueError("Cannot take the square root of a negative number.")
    return math.sqrt(number)


if __name__ == "__main__":
    # Non-interactive demo
    for value in (9, 25, 2, 144):
        print(f"sqrt({value}) = {square_root(value)}")
