"""
Question 83
Difficulty: Medium
Question: Separate even and odd numbers into two lists.
Solution for Python Logic-Building Question Bank
"""


def separate_even_odd(numbers):
    """Return two lists: (evens, odds)."""
    evens = [n for n in numbers if n % 2 == 0]
    odds = [n for n in numbers if n % 2 != 0]
    return evens, odds


if __name__ == "__main__":
    data = [10, 15, 22, 33, 47, 58, 60, 71]
    evens, odds = separate_even_odd(data)
    print(f"Original : {data}")
    print(f"Evens    : {evens}")
    print(f"Odds     : {odds}")
