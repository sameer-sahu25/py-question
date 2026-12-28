"""
Question 103 (Medium): Merge two dictionaries and handle duplicate keys.
Solution for Python Logic-Building Question Bank
"""


def merge_dicts(a, b):
    """Merge two dictionaries. On duplicate keys, the second dictionary wins."""
    merged = dict(a)
    for key, value in b.items():
        merged[key] = value  # overwrite on duplicate keys
    return merged


def merge_and_sum(a, b):
    """Alternative: sum values for duplicate keys."""
    merged = dict(a)
    for key, value in b.items():
        merged[key] = merged.get(key, 0) + value
    return merged


if __name__ == "__main__":
    dict_a = {"Maths": 80, "Science": 75, "English": 90}
    dict_b = {"Science": 85, "History": 70}

    print("Dict A:", dict_a)
    print("Dict B:", dict_b)

    print("\nMerged (B overwrites duplicates):", merge_dicts(dict_a, dict_b))
    print("Merged (duplicates summed)      :", merge_and_sum(dict_a, dict_b))
