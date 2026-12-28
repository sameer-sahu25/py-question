"""
Question 22 (Medium)

Question: Calculate the roots or discriminant of a quadratic equation.

Solution for Python Logic-Building Question Bank
"""

import math


def solve_quadratic(a, b, c):
    """Return the discriminant and the roots of ax^2 + bx + c = 0.

    Returns (discriminant, roots) where roots is a tuple:
      - two real roots if discriminant > 0
      - one repeated root if discriminant == 0
      - a message (and no real roots) if discriminant < 0
    """
    discriminant = b ** 2 - 4 * a * c

    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return discriminant, (root1, root2)
    if discriminant == 0:
        root = -b / (2 * a)
        return discriminant, (root,)
    return discriminant, None  # no real roots


if __name__ == "__main__":
    # Example: x^2 - 5x + 6 = 0  -> roots 2 and 3
    a, b, c = 1, -5, 6

    discriminant, roots = solve_quadratic(a, b, c)
    print(f"Equation    : {a}x^2 + ({b})x + ({c}) = 0")
    print(f"Discriminant: {discriminant}")

    if roots is None:
        print("Roots       : No real roots (discriminant < 0)")
    elif len(roots) == 1:
        print(f"Roots       : One repeated root x = {roots[0]}")
    else:
        print(f"Roots       : x1 = {roots[0]}, x2 = {roots[1]}")
