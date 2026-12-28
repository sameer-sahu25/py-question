"""
Question 23 (Medium)

Question: Find the hypotenuse of a right triangle using the math module.

Solution for Python Logic-Building Question Bank
"""

import math


def hypotenuse(a, b):
    """Return the hypotenuse of a right triangle with legs a and b."""
    return math.hypot(a, b)


if __name__ == "__main__":
    a = 3
    b = 4

    h = hypotenuse(a, b)
    print(f"Side a    : {a}")
    print(f"Side b    : {b}")
    print(f"Hypotenuse: {h}")
    print(f"(3-4-5 triangle check: {h} == 5.0)")
