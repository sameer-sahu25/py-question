"""
Question 212 (Medium): Write a decorator that measures a function's execution
time.

Solution for Python Logic-Building Question Bank
"""

import functools
import time


def timed(func):
    """Decorator: print how long func took to run."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.6f} seconds")
        return result
    return wrapper


@timed
def sum_to_n(n):
    return sum(range(n))


if __name__ == "__main__":
    print("Result:", sum_to_n(1_000_000))
    print("Result:", sum_to_n(10))
