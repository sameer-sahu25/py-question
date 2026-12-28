"""
Question 24 (Easy)

Question: Check whether a number is positive, negative or zero.

Solution for Python Logic-Building Question Bank
"""


def check_number(n):
    """Return whether n is 'positive', 'negative' or 'zero'."""
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"


if __name__ == "__main__":
    for value in [7, -3, 0]:
        print(f"{value} is {check_number(value)}.")
