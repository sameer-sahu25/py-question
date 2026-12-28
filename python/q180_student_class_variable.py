"""
Question 180 (Easy): Create a class variable shared by all Student objects.

Solution for Python Logic-Building Question Bank
"""


class Student:
    # Class variable shared by every instance.
    school = "Green Valley High"

    def __init__(self, name):
        self.name = name


if __name__ == "__main__":
    s1 = Student("Asha")
    s2 = Student("Ravi")
    print(f"{s1.name} attends {Student.school}")
    print(f"{s2.name} attends {Student.school}")
    # Changing it on the class affects all instances.
    Student.school = "Sunrise School"
    print("After class-level change:")
    print(f"{s1.name} attends {Student.school}")
    print(f"{s2.name} attends {Student.school}")
