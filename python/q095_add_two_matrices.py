"""
Question 95 (Medium): Add two matrices of the same dimensions.
Solution for Python Logic-Building Question Bank
"""


def add_matrices(a, b):
    """Return the element-wise sum of two matrices of equal size."""
    rows = len(a)
    cols = len(a[0])
    return [[a[r][c] + b[r][c] for c in range(cols)] for r in range(rows)]


if __name__ == "__main__":
    matrix_a = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    matrix_b = [
        [10, 20, 30],
        [40, 50, 60],
    ]

    print("Matrix A:")
    for row in matrix_a:
        print(row)

    print("\nMatrix B:")
    for row in matrix_b:
        print(row)

    print("\nA + B:")
    for row in add_matrices(matrix_a, matrix_b):
        print(row)
