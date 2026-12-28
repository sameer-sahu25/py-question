"""
Question 213 (Medium): Write a decorator that logs function calls and preserves
metadata with functools.wraps.

Solution for Python Logic-Building Question Bank
"""

import functools


def log_calls(func):
    """Decorator: log arguments and result; keep original metadata."""
    # functools.wraps copies __name__, __doc__, __module__, etc. onto wrapper.
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"CALL {func.__name__}(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"RETURN {func.__name__} -> {result}")
        return result
    return wrapper


@log_calls
def add(a, b):
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    add(2, 3)
    # Metadata is preserved thanks to functools.wraps:
    print("\nadd.__name__ =", add.__name__)
    print("add.__doc__  =", add.__doc__)
