"""
Question 90
Difficulty: Easy
Question: Create a 3-by-3 matrix and print every element.
Solution for Python Logic-Building Question Bank
"""


def print_matrix(matrix):
    """Print every element of a 3x3 matrix, both as a grid and one per line."""
    print("Matrix grid:")
    for row in matrix:
        for value in row:
            print(f"{value:>4}", end="")
        print()

    print("\nEvery element:")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            print(f"matrix[{i}][{j}] = {matrix[i][j]}")


if __name__ == "__main__":
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    print_matrix(matrix)
