"""
Question 79
Difficulty: Medium
Question: Print a hollow square pattern.
Solution for Python Logic-Building Question Bank
"""


def print_hollow_square(size=5):
    """Print a hollow square of stars of the given size."""
    for i in range(size):
        for j in range(size):
            # print star on the border, spaces inside
            if i == 0 or i == size - 1 or j == 0 or j == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


if __name__ == "__main__":
    print_hollow_square(5)
