"""
Question 181 (Medium): Count how many objects are created using a class
variable.

Solution for Python Logic-Building Question Bank
"""


class Student:
    count = 0  # class variable tracking the number of instances

    def __init__(self, name):
        self.name = name
        Student.count += 1  # increment on every construction


if __name__ == "__main__":
    print("Before:", Student.count)
    s1 = Student("Asha")
    s2 = Student("Ravi")
    s3 = Student("Meera")
    print("After creating 3 students:", Student.count)
    print("Accessible via instance too:", s1.count)
