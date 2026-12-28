"""
Question 145 (Medium)
Flatten a 2D list using a comprehension.
Solution for Python Logic-Building Question Bank
"""


def flatten(matrix):
    """Return a flattened 1D list from a 2D list."""
    return [item for row in matrix for item in row]


if __name__ == "__main__":
    # Non-interactive demo
    matrix = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
    print(f"2D list: {matrix}")
    print(f"Flattened: {flatten(matrix)}")
