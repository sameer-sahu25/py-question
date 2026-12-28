"""
Question 142 (Medium)
Check whether all required fields exist as keys in a dictionary.
Solution for Python Logic-Building Question Bank
"""


def has_all_fields(record, required_fields):
    """Return True if every required field is present as a key in record."""
    return all(field in record for field in required_fields)


def missing_fields(record, required_fields):
    """Return the list of required fields missing from the record."""
    return [field for field in required_fields if field not in record]


if __name__ == "__main__":
    # Non-interactive demo
    required = ["name", "age", "email"]
    user = {"name": "Alice", "age": 25, "email": "alice@example.com"}

    print(f"Required fields: {required}")
    print(f"All present? {has_all_fields(user, required)}")

    partial = {"name": "Bob", "age": 30}
    print(f"All present for {partial}? {has_all_fields(partial, required)}")
    print(f"Missing: {missing_fields(partial, required)}")
