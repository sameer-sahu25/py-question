"""
Question 120 (Medium): Simulate N rolls and display the frequency of each total.
Solution for Python Logic-Building Question Bank
"""

import random


def two_dice_totals(num_rolls, seed=42):
    """Roll two dice num_rolls times; return dict of total -> frequency."""
    rng = random.Random(seed)
    frequency = {total: 0 for total in range(2, 13)}
    for _ in range(num_rolls):
        total = rng.randint(1, 6) + rng.randint(1, 6)
        frequency[total] += 1
    return frequency


if __name__ == "__main__":
    n = 1000
    frequency = two_dice_totals(n, seed=42)

    print(f"Frequency of each total over {n} rolls:")
    for total in range(2, 13):
        count = frequency[total]
        bar = "#" * (count // 10)
        print(f"  Total {total:>2}: {count:>4} {bar}")
