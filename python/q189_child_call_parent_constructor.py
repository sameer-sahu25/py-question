"""
Question 189 (Easy): Call the parent constructor from a child class.

Solution for Python Logic-Building Question Bank
"""


class Animal:
    def __init__(self, name):
        self.name = name
        print(f"Animal constructor: name set to {self.name}")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # call the parent constructor
        self.breed = breed
        print(f"Dog constructor: breed set to {self.breed}")


if __name__ == "__main__":
    dog = Dog("Rex", "Labrador")
    print(f"Result -> {dog.name} ({dog.breed})")
