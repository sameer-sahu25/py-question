"""
Question 134 (Medium)
Find the maximum value passed through *args.
Solution for Python Logic-Building Question Bank
"""


def maximum(*args):
    """Return the maximum among the given arguments (None if empty)."""
    if not args:
        return None
    highest = args[0]
    for value in args[1:]:
        if value > highest:
            highest = value
    return highest


if __name__ == "__main__":
    # Non-interactive demo
    print("maximum(3, 7, 2, 9, 5) =", maximum(3, 7, 2, 9, 5))
    print("maximum(-4, -9, -1) =", maximum(-4, -9, -1))
    print("maximum(42) =", maximum(42))
    print("maximum() =", maximum())
