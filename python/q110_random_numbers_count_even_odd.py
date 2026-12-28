"""
Question 110 (Medium): Generate a list of 10 random numbers and count even and odd values.
Solution for Python Logic-Building Question Bank
"""

import random


def count_even_odd(numbers):
    """Return (even_count, odd_count)."""
    even = sum(1 for n in numbers if n % 2 == 0)
    return even, len(numbers) - even


if __name__ == "__main__":
    rng = random.Random(42)
    numbers = [rng.randint(1, 100) for _ in range(10)]

    print("Random numbers:", numbers)
    even, odd = count_even_odd(numbers)
    print(f"Even count: {even}")
    print(f"Odd count : {odd}")
