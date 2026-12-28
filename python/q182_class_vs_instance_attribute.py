"""
Question 182 (Medium): Demonstrate the difference between changing a class
attribute and creating an instance attribute.

Solution for Python Logic-Building Question Bank
"""


class Student:
    school = "Green Valley High"  # class attribute

    def __init__(self, name):
        self.name = name


if __name__ == "__main__":
    s1 = Student("Asha")
    s2 = Student("Ravi")

    print("Initial school (both):", s1.school, "|", s2.school)

    # 1) Changing the CLASS attribute affects all instances without overrides.
    Student.school = "Sunrise School"
    print("After class change:", s1.school, "|", s2.school)

    # 2) Creating an INSTANCE attribute shadows the class attribute for s1 only.
    s1.school = "My Own School"
    print("After instance attribute on s1:")
    print("  s1.school =", s1.school, "(instance attribute)")
    print("  s2.school =", s2.school, "(still class attribute)")

    # The class attribute itself is unchanged by the instance assignment.
    print("  Student.school =", Student.school)
