"""
Question 78
Difficulty: Medium
Question: Print multiplication tables from 1 to 10.
Solution for Python Logic-Building Question Bank
"""


def print_all_tables(up_to=10):
    """Print multiplication tables for numbers 1..up_to."""
    for number in range(1, up_to + 1):
        print(f"--- Table of {number} ---")
        for i in range(1, 11):
            print(f"{number} x {i} = {number * i}")
        print()


if __name__ == "__main__":
    print_all_tables(10)
