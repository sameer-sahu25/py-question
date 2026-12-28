"""
Question 155 (Medium)
Split a calculator into modules for operations and user interface.
Solution for Python Logic-Building Question Bank

This is the 'operations' module that contains the pure calculation logic.
It is used by q155_calculator_ui.py.
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


# Maps a menu choice to a (label, function) pair.
OPERATIONS = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}
