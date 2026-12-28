"""
Question 122 (Easy)
Write a function that returns the square of a number.
Solution for Python Logic-Building Question Bank
"""


def square(number):
    """Return the square of the given number."""
    return number * number


if __name__ == "__main__":
    # Non-interactive demo
    for value in (2, 5, 10, 12):
        print(f"square({value}) = {square(value)}")
