"""
Question 141 (Medium)
Find which values from one list are present in another using membership operators.
Solution for Python Logic-Building Question Bank
"""


def common_values(list_a, list_b):
    """Return values from list_a that also exist in list_b (in order)."""
    return [value for value in list_a if value in list_b]


if __name__ == "__main__":
    # Non-interactive demo
    list_a = [1, 2, 3, 4, 5]
    list_b = [4, 5, 6, 7]
    print(f"List A : {list_a}")
    print(f"List B : {list_b}")
    print(f"Common values: {common_values(list_a, list_b)}")
