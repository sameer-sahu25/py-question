"""
Question 92 (Medium): Calculate the sum of each row and each column.
Solution for Python Logic-Building Question Bank
"""


def row_sums(matrix):
    """Return a list with the sum of each row."""
    return [sum(row) for row in matrix]


def column_sums(matrix):
    """Return a list with the sum of each column."""
    rows = len(matrix)
    cols = len(matrix[0])
    return [sum(matrix[r][c] for r in range(rows)) for c in range(cols)]


if __name__ == "__main__":
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]

    print("Matrix:")
    for row in matrix:
        print(row)

    print("\nRow sums   :", row_sums(matrix))
    print("Column sums:", column_sums(matrix))
