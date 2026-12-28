"""
Question 192 (Easy): Create Dog and Cat classes with the same speak() method.

Solution for Python Logic-Building Question Bank
"""


class Dog:
    def speak(self):
        print("Woof!")


class Cat:
    def speak(self):
        print("Meow!")


if __name__ == "__main__":
    for animal in (Dog(), Cat()):
        animal.speak()  # same call, different behaviour
