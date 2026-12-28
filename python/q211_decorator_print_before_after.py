"""
Question 211 (Easy): Write a decorator that prints a message before and after a
function.

Solution for Python Logic-Building Question Bank
"""


def announce(func):
    """Decorator: print a line before and after calling func."""
    def wrapper(*args, **kwargs):
        print(f"Before calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"After calling {func.__name__}")
        return result
    return wrapper


@announce
def greet(name):
    print(f"Hello, {name}!")


if __name__ == "__main__":
    greet("Asha")
