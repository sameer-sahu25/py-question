"""
Question 70
Difficulty: Medium
Question: Count the number of digits in an integer using a loop.
Solution for Python Logic-Building Question Bank
"""


def count_digits(number):
    """Count digits of an integer using a loop. Handles 0 correctly."""
    number = abs(number)
    if number == 0:
        return 1
    count = 0
    while number > 0:
        number //= 10
        count += 1
    return count


if __name__ == "__main__":
    demo_value = 123456789
    print(f"Number : {demo_value}")
    print(f"Digits : {count_digits(demo_value)}")
    print(f"Digits in 0: {count_digits(0)}")
