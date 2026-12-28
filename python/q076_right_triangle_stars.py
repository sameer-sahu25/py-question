"""
Question 76
Difficulty: Easy
Question: Print a right-angled triangle star pattern.
Solution for Python Logic-Building Question Bank
"""


def print_right_triangle(rows=5):
    """Print a right-angled triangle of stars with the given number of rows."""
    for i in range(1, rows + 1):
        print("* " * i)


if __name__ == "__main__":
    print_right_triangle(5)
