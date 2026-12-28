"""
Question 94 (Medium): Transpose a matrix.
Solution for Python Logic-Building Question Bank
"""


def transpose(matrix):
    """Return the transpose of a matrix (rows become columns)."""
    rows = len(matrix)
    cols = len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


if __name__ == "__main__":
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
    ]

    print("Original matrix:")
    for row in matrix:
        print(row)

    print("\nTransposed matrix:")
    for row in transpose(matrix):
        print(row)
