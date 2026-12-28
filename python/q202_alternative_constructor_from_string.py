"""
Question 202 (Medium): Create an alternative constructor that builds an object
from a string.

Solution for Python Logic-Building Question Bank
"""


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def from_string(cls, text):
        """Alternative constructor: build a Point from 'x,y'."""
        x_str, y_str = text.split(",")
        return cls(float(x_str), float(y_str))

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


if __name__ == "__main__":
    # Normal constructor.
    p1 = Point(1, 2)
    # Alternative constructor from a string.
    p2 = Point.from_string("3.5, 4.5")
    print("p1:", p1)
    print("p2:", p2)
