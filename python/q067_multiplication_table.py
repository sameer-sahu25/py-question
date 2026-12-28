"""
Question 67
Difficulty: Easy
Question: Print the multiplication table of a given number.
Solution for Python Logic-Building Question Bank
"""


def multiplication_table(number, up_to=10):
    """Print the multiplication table of number from 1 to up_to."""
    for i in range(1, up_to + 1):
        print(f"{number} x {i} = {number * i}")


if __name__ == "__main__":
    number = 7
    print(f"Multiplication table of {number}:")
    multiplication_table(number)
