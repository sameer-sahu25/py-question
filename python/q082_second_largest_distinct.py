"""
Question 82
Difficulty: Medium
Question: Find the second-largest distinct number in a list.
Solution for Python Logic-Building Question Bank
"""


def second_largest(numbers):
    """Return the second-largest distinct value, or None if not available."""
    distinct = sorted(set(numbers), reverse=True)
    if len(distinct) < 2:
        return None
    return distinct[1]


if __name__ == "__main__":
    data = [45, 12, 89, 89, 23, 67]
    result = second_largest(data)
    print(f"List            : {data}")
    print(f"Second largest  : {result}")

    print(f"No distinct 2nd : {second_largest([5, 5, 5])}")
