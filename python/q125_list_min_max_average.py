"""
Question 125 (Medium)
Write a function that accepts a list and returns its minimum, maximum and average.
Solution for Python Logic-Building Question Bank
"""


def summarize(numbers):
    """Return (minimum, maximum, average) for a non-empty list of numbers."""
    if not numbers:
        raise ValueError("The list must not be empty.")
    lowest = min(numbers)
    highest = max(numbers)
    average = sum(numbers) / len(numbers)
    return lowest, highest, average


if __name__ == "__main__":
    # Non-interactive demo
    data = [23, 5, 78, 12, 90, 45]
    minimum, maximum, avg = summarize(data)
    print(f"List: {data}")
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
    print(f"Average: {avg:.2f}")
