"""
Question 69
Difficulty: Medium
Question: Find the factorial of a number.
Solution for Python Logic-Building Question Bank
"""


def factorial(n):
    """Return n! computed iteratively. 0! == 1."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    number = 6
    print(f"{number}! = {factorial(number)}")
