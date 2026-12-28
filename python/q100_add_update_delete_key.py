"""
Question 100 (Easy): Add, update and delete a key.
Solution for Python Logic-Building Question Bank
"""


def demo_dict_operations():
    """Demonstrate adding, updating and deleting a key in a dictionary."""
    student = {"name": "Aarav", "roll_number": 101}

    # Add a new key
    student["marks"] = 88
    print("After adding 'marks':", student)

    # Update an existing key
    student["marks"] = 95
    print("After updating 'marks':", student)

    # Delete a key
    del student["roll_number"]
    print("After deleting 'roll_number':", student)

    return student


if __name__ == "__main__":
    demo_dict_operations()
