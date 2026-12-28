"""
Question 207 (Medium): Implement __add__() for a custom Vector class.

Solution for Python Logic-Building Question Bank
"""


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        # Enables v1 + v2 by adding components.
        return Vector(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


if __name__ == "__main__":
    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    print(f"{v1} + {v2} = {v1 + v2}")
    print(f"{Vector(0, 0)} + {Vector(5, -2)} = {Vector(0, 0) + Vector(5, -2)}")
