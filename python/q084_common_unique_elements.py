"""
Question 84
Difficulty: Medium
Question: Find common and unique elements between two lists.
Solution for Python Logic-Building Question Bank
"""


def compare_lists(list_a, list_b):
    """Return (common, unique_to_a, unique_to_b, unique_overall)."""
    set_a, set_b = set(list_a), set(list_b)
    common = set_a & set_b            # elements in both
    only_a = set_a - set_b            # only in A
    only_b = set_b - set_a            # only in B
    unique_overall = set_a ^ set_b    # in exactly one list
    return common, only_a, only_b, unique_overall


if __name__ == "__main__":
    list_a = [1, 2, 3, 4, 5]
    list_b = [4, 5, 6, 7, 8]

    common, only_a, only_b, unique_overall = compare_lists(list_a, list_b)
    print(f"List A          : {list_a}")
    print(f"List B          : {list_b}")
    print(f"Common          : {sorted(common)}")
    print(f"Only in A       : {sorted(only_a)}")
    print(f"Only in B       : {sorted(only_b)}")
    print(f"Unique overall  : {sorted(unique_overall)}")
