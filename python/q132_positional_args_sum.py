"""
Question 132 (Easy)
Write a function that adds any number of positional arguments.
Solution for Python Logic-Building Question Bank
"""


def add_all(*numbers):
    """Return the sum of any number of positional arguments."""
    return sum(numbers)


if __name__ == "__main__":
    # Non-interactive demo
    print("add_all() =", add_all())
    print("add_all(5) =", add_all(5))
    print("add_all(1, 2, 3) =", add_all(1, 2, 3))
    print("add_all(10, 20, 30, 40) =", add_all(10, 20, 30, 40))
