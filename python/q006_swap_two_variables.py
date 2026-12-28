"""
Question 6 (Easy)

Question: Swap the values of two variables.

Solution for Python Logic-Building Question Bank
"""


def swap_values(a, b):
    """Swap two values and return the swapped pair."""
    print(f"Before swap: a = {a}, b = {b}")
    # Pythonic swap using tuple packing/unpacking
    a, b = b, a
    print(f"After swap:  a = {a}, b = {b}")
    return a, b


def swap_values_temp(a, b):
    """Swap two values using a temporary variable (classic approach)."""
    temp = a
    a = b
    b = temp
    return a, b


if __name__ == "__main__":
    swap_values(10, 20)
    print("Using temp variable ->", swap_values_temp(1, 2))
