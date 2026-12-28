"""
Question 204 (Easy): Implement __str__() for a Student object.

Solution for Python Logic-Building Question Bank
"""


class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def __str__(self):
        # Human-readable representation used by print() and str().
        return f"Student(name={self.name}, roll={self.roll_number})"


if __name__ == "__main__":
    s = Student("Asha", 101)
    print(s)
    print("str(s) =", str(s))
