"""
Question 154 (Medium)
Create your own module containing arithmetic functions and import it into another file.
Solution for Python Logic-Building Question Bank

This is the reusable helper module. Its functions are imported by
q154_import_mymath.py to demonstrate module usage.
"""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
