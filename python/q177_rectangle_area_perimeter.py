"""
Question 177 (Easy): Create a Rectangle class with area() and perimeter()
methods.

Solution for Python Logic-Building Question Bank
"""


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


if __name__ == "__main__":
    rect = Rectangle(5, 3)
    print(f"Rectangle {rect.width}x{rect.height}")
    print("Area     :", rect.area())
    print("Perimeter:", rect.perimeter())
