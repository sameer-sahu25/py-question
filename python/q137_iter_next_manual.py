"""
Question 137 (Medium)
Use iter() and next() to manually read values from an iterator.
Solution for Python Logic-Building Question Bank
"""


def manual_iterate(data):
    """Manually read values from an iterator using iter() and next()."""
    iterator = iter(data)
    while True:
        try:
            value = next(iterator)
            print(f"  next value: {value}")
        except StopIteration:
            print("  Iterator exhausted.")
            break


if __name__ == "__main__":
    # Non-interactive demo
    print("Reading from a list:")
    manual_iterate([100, 200, 300])

    print("Reading from a string:")
    manual_iterate("Hi")
