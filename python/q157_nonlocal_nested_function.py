"""
Question 157 (Medium)
Use nonlocal in a nested function to update an enclosing variable.
Solution for Python Logic-Building Question Bank
"""


def make_counter():
    """Return a counter function that increments an enclosing variable."""
    count = 0  # enclosing (nonlocal) variable

    def increment():
        nonlocal count  # bind to the enclosing 'count', not a new local
        count += 1
        return count

    return increment


def outer_demo():
    """Show nonlocal updating inside a nested function."""
    total = 0

    def add(value):
        nonlocal total
        total += value

    add(10)
    add(5)
    add(20)
    print(f"Enclosing 'total' after nested updates: {total}")


if __name__ == "__main__":
    # Non-interactive demo
    counter = make_counter()
    print("Counter calls:")
    for _ in range(5):
        print(f"  current count = {counter()}")

    outer_demo()
