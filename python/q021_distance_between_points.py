"""
Question 21 (Medium)

Question: Calculate the distance between two points using the distance formula.

Solution for Python Logic-Building Question Bank
"""

import math


def distance(x1, y1, x2, y2):
    """Return the Euclidean distance between two points (x1, y1) and (x2, y2)."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


if __name__ == "__main__":
    x1, y1 = 2, 3
    x2, y2 = 8, 11

    d = distance(x1, y1, x2, y2)
    print(f"Point 1 : ({x1}, {y1})")
    print(f"Point 2 : ({x2}, {y2})")
    print(f"Distance: {d:.4f}")
