"""
Question 184 (Medium): Create Person, Student and Teacher classes with inherited
attributes.

Solution for Python Logic-Building Question Bank
"""


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}, {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, roll_number):
        super().__init__(name, age)  # reuse the parent constructor
        self.roll_number = roll_number

    def introduce(self):
        print(f"Student {self.name}, age {self.age}, roll {self.roll_number}.")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(f"Teacher {self.name}, age {self.age}, teaches {self.subject}.")


if __name__ == "__main__":
    Person("Sam", 30).introduce()
    Student("Asha", 16, 101).introduce()
    Teacher("Mr. Rao", 45, "Maths").introduce()
