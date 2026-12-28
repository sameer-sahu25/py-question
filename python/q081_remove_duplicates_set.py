"""
Question 81
Difficulty: Easy
Question: Remove duplicates from a list using a set.
Solution for Python Logic-Building Question Bank
"""


def remove_duplicates(items):
    """Remove duplicate values while preserving original order."""
    seen = set()
    unique = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


if __name__ == "__main__":
    data = [1, 2, 2, 3, 4, 4, 5, 1, 6]
    print(f"Original      : {data}")
    print(f"Without dups  : {remove_duplicates(data)}")
    print(f"Using set()   : {list(set(data))}")
