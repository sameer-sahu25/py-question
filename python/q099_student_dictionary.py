"""
Question 99 (Easy): Create a dictionary for a student with name, roll number and marks.
Solution for Python Logic-Building Question Bank
"""


def create_student(name, roll_number, marks):
    """Return a student dictionary."""
    return {
        "name": name,
        "roll_number": roll_number,
        "marks": marks,
    }


if __name__ == "__main__":
    student = create_student("Aarav", 101, 88)
    print("Student dictionary:")
    for key, value in student.items():
        print(f"  {key}: {value}")

    print("\nName        :", student["name"])
    print("Roll number :", student["roll_number"])
    print("Marks       :", student["marks"])
