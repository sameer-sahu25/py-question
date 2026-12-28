"""
Question 176 (Easy): Create a Student class with name and roll number attributes.

Solution for Python Logic-Building Question Bank
"""


class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number


if __name__ == "__main__":
    s1 = Student("Asha", 101)
    s2 = Student("Ravi", 102)
    print(f"Student 1: {s1.name}, roll {s1.roll_number}")
    print(f"Student 2: {s2.name}, roll {s2.roll_number}")
