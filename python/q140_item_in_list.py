"""
Question 140 (Easy)
Check whether an item exists in a list.
Solution for Python Logic-Building Question Bank
"""


def check_item(items, target):
    """Return True if the item exists in the list."""
    return target in items


if __name__ == "__main__":
    # Non-interactive demo
    numbers = [10, 20, 30, 40]
    for target in (20, 50, 40):
        found = check_item(numbers, target)
        print(f"{target} in {numbers}? {found}")
