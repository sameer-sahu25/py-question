"""
Question 91 (Easy): Find the sum of all elements in a matrix.
Solution for Python Logic-Building Question Bank
"""


def matrix_sum(matrix):
    """Return the sum of every element in a 2D matrix."""
    total = 0
    for row in matrix:
        for value in row:
            total += value
    return total


if __name__ == "__main__":
    # Demo matrix
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    print("Matrix:")
    for row in matrix:
        print(row)

    print("\nSum of all elements:", matrix_sum(matrix))
