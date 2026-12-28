"""
Question 61
Difficulty: Medium
Question: Find the sum of digits of a number.
Solution for Python Logic-Building Question Bank
"""


def sum_of_digits(number):
    """Return the sum of the digits of an integer (works for negatives)."""
    total = 0
    number = abs(number)
    while number > 0:
        total += number % 10      # take the last digit
        number //= 10             # drop the last digit
    return total


if __name__ == "__main__":
    demo_value = 9875
    print(f"Number       : {demo_value}")
    print(f"Sum of digits: {sum_of_digits(demo_value)}")
