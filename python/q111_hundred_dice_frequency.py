"""
Question 111 (Medium): Simulate 100 dice rolls and calculate the frequency of each face.
Solution for Python Logic-Building Question Bank
"""

import random


def roll_frequency(num_rolls, seed=42):
    """Roll a die num_rolls times; return a dict of face -> frequency."""
    rng = random.Random(seed)
    frequency = {face: 0 for face in range(1, 7)}
    for _ in range(num_rolls):
        frequency[rng.randint(1, 6)] += 1
    return frequency


if __name__ == "__main__":
    frequency = roll_frequency(100, seed=42)
    print("Frequency of each face over 100 rolls:")
    for face in range(1, 7):
        print(f"  Face {face}: {frequency[face]}")
