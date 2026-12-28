"""
Question 77
Difficulty: Medium
Question: Print a pyramid and an inverted pyramid.
Solution for Python Logic-Building Question Bank
"""


def print_pyramid(rows):
    """Print a centered star pyramid with the given number of rows."""
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        stars = "* " * i
        print(spaces + stars)


def print_inverted_pyramid(rows):
    """Print a centered inverted star pyramid."""
    for i in range(rows, 0, -1):
        spaces = " " * (rows - i)
        stars = "* " * i
        print(spaces + stars)


if __name__ == "__main__":
    rows = 5
    print("Pyramid:")
    print_pyramid(rows)
    print("\nInverted Pyramid:")
    print_inverted_pyramid(rows)
