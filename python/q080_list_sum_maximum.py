"""
Question 80
Difficulty: Easy
Question: Create a list of five numbers and find its sum and maximum.
Solution for Python Logic-Building Question Bank
"""


def find_sum_and_max(numbers):
    """Return (sum, maximum) of a list of numbers."""
    return sum(numbers), max(numbers)


if __name__ == "__main__":
    numbers = [12, 45, 7, 89, 23]
    total, maximum = find_sum_and_max(numbers)
    print(f"List     : {numbers}")
    print(f"Sum      : {total}")
    print(f"Maximum  : {maximum}")
