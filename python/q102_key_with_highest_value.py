"""
Question 102 (Medium): Find the key with the highest value in a dictionary.
Solution for Python Logic-Building Question Bank
"""


def key_with_highest_value(mapping):
    """Return (key, value) for the entry with the largest value."""
    best_key = None
    best_value = None
    for key, value in mapping.items():
        if best_value is None or value > best_value:
            best_key = key
            best_value = value
    return best_key, best_value


if __name__ == "__main__":
    scores = {"Aarav": 88, "Diya": 95, "Kabir": 72, "Meera": 91}

    print("Scores:", scores)
    key, value = key_with_highest_value(scores)
    print(f"\nHighest: {key} with value {value}")
