"""
Question 93 (Medium): Find the largest element and its row/column position.
Solution for Python Logic-Building Question Bank
"""


def largest_element(matrix):
    """Return (value, row_index, col_index) for the largest element."""
    largest = matrix[0][0]
    position = (0, 0)

    for r, row in enumerate(matrix):
        for c, value in enumerate(row):
            if value > largest:
                largest = value
                position = (r, c)

    return largest, position[0], position[1]


if __name__ == "__main__":
    matrix = [
        [10, 25, 3],
        [4, 5, 99],
        [7, 8, 60],
    ]

    print("Matrix:")
    for row in matrix:
        print(row)

    value, r, c = largest_element(matrix)
    print(f"\nLargest element: {value} at row {r}, column {c}")
