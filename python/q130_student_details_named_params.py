"""
Question 130 (Medium)
Create a student-details function and call it using named parameters.
Solution for Python Logic-Building Question Bank
"""


def student_details(name, roll_no, marks, grade):
    """Print student details in a readable format."""
    print(f"Name   : {name}")
    print(f"Roll No: {roll_no}")
    print(f"Marks  : {marks}")
    print(f"Grade  : {grade}")
    print("-" * 25)


if __name__ == "__main__":
    # Non-interactive demo using named parameters
    student_details(name="Alice", roll_no=101, marks=92, grade="A")
    student_details(grade="B", marks=78, roll_no=102, name="Bob")
