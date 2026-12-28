"""
Question 26 (Medium)

Question: Find the largest of three numbers.

Solution for Python Logic-Building Question Bank
"""


def largest_of_three(a, b, c):
    """Return the largest of the three numbers."""
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


if __name__ == "__main__":
    a, b, c = 12, 45, 30
    largest = largest_of_three(a, b, c)
    print(f"Numbers: {a}, {b}, {c}")
    print(f"Largest: {largest}")
