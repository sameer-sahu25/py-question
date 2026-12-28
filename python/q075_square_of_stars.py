"""
Question 75
Difficulty: Easy
Question: Print a 5-by-5 square of stars.
Solution for Python Logic-Building Question Bank
"""


def print_square(size=5):
    """Print a solid size x size square of stars."""
    for _ in range(size):
        print("* " * size)


if __name__ == "__main__":
    print_square(5)
