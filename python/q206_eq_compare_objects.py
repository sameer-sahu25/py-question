"""
Question 206 (Medium): Implement __eq__() to compare two objects by their data.

Solution for Python Logic-Building Question Bank
"""


class Student:
    def __init__(self, name, roll_number):
        self.name = name
        self.roll_number = roll_number

    def __eq__(self, other):
        # Compare by data, not by identity.
        if not isinstance(other, Student):
            return NotImplemented
        return (self.name, self.roll_number) == (other.name, other.roll_number)

    def __repr__(self):
        return f"Student({self.name!r}, {self.roll_number})"


if __name__ == "__main__":
    a = Student("Asha", 101)
    b = Student("Asha", 101)   # same data
    c = Student("Ravi", 102)   # different data
    print("a == b:", a == b)   # True (same data)
    print("a == c:", a == c)   # False
    print("a is b:", a is b)   # False (different objects)
