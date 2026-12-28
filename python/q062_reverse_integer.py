"""
Question 62
Difficulty: Medium
Question: Reverse an integer using a while loop.
Solution for Python Logic-Building Question Bank
"""


def reverse_integer(number):
    """Reverse the digits of an integer using a while loop."""
    sign = -1 if number < 0 else 1
    number = abs(number)
    reversed_num = 0
    while number > 0:
        digit = number % 10
        reversed_num = reversed_num * 10 + digit
        number //= 10
    return sign * reversed_num


if __name__ == "__main__":
    demo_value = 12345
    print(f"Original: {demo_value}")
    print(f"Reversed: {reverse_integer(demo_value)}")
