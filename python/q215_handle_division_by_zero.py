"""
Question 215 - Easy
Q: Handle division by zero.
Solution for Python Logic-Building Question Bank
"""

def safe_divide(a, b):
    """Return a / b, or a friendly message when b is zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: cannot divide by zero."


if __name__ == "__main__":
    # Non-interactive demo.
    print(safe_divide(10, 2))    # 5.0
    print(safe_divide(10, 0))    # friendly error message
    print(safe_divide(7, 4))     # 1.75
