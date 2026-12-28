"""
Question 68
Difficulty: Easy
Question: Find the sum of numbers from 1 to N.
Solution for Python Logic-Building Question Bank
"""


def sum_1_to_n(n):
    """Return sum of 1..n using the arithmetic series formula."""
    return n * (n + 1) // 2


def sum_1_to_n_loop(n):
    """Return sum of 1..n using a loop (alternative approach)."""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


if __name__ == "__main__":
    n = 100
    print(f"N = {n}")
    print(f"Sum (formula) = {sum_1_to_n(n)}")
    print(f"Sum (loop)    = {sum_1_to_n_loop(n)}")
