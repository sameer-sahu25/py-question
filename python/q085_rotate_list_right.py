"""
Question 85
Difficulty: Medium
Question: Rotate a list to the right by K positions.
Solution for Python Logic-Building Question Bank
"""


def rotate_right(items, k):
    """Return a new list rotated to the right by k positions."""
    if not items:
        return items
    k = k % len(items)               # handle k larger than list length
    return items[-k:] + items[:-k] if k else items[:]


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    k = 2
    print(f"Original        : {data}")
    print(f"Rotated by {k}   : {rotate_right(data, k)}")
    print(f"Rotated by 7    : {rotate_right(data, 7)}")
