"""
Question 10 (Easy)

Question: Convert 5.75 into an integer and observe the result.

Solution for Python Logic-Building Question Bank
"""


def to_integer(value):
    """Convert a float to an integer using int()."""
    return int(value)


if __name__ == "__main__":
    value = 5.75
    converted = to_integer(value)

    print(f"Original value : {value} (type {type(value).__name__})")
    print(f"After int()    : {converted} (type {type(converted).__name__})")
    print()
    print("Observation: int() truncates towards zero; it does NOT round.")
    print("So 5.75 becomes 5 (the fractional part .75 is discarded).")
