"""
Question 183 (Easy): Create an Animal parent class and Dog child class.

Solution for Python Logic-Building Question Bank
"""


class Animal:
    def eat(self):
        print("The animal is eating.")


class Dog(Animal):  # Dog inherits from Animal
    def bark(self):
        print("The dog is barking.")


if __name__ == "__main__":
    d = Dog()
    d.eat()   # inherited from Animal
    d.bark()  # defined in Dog
