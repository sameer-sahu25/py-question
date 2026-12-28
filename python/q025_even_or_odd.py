"""
Question 25 (Easy)

Question: Check whether a number is even or odd.

Solution for Python Logic-Building Question Bank
"""


def even_or_odd(n):
    """Return 'Even' or 'Odd' for the given integer."""
    return "Even" if n % 2 == 0 else "Odd"


if __name__ == "__main__":
    for value in [10, 7, 0, -4, 15]:
        print(f"{value} is {even_or_odd(value)}.")
