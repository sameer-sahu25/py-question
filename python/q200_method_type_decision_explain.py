"""
Question 200 (Medium): Decide whether a method should be static, instance or
class method and justify the choice.

Solution for Python Logic-Building Question Bank
"""


class Circle:
    pi = 3.14159  # class-level constant

    def __init__(self, radius):
        self.radius = radius          # instance data

    # INSTANCE method: needs access to per-object data (self.radius).
    def area(self):
        return Circle.pi * self.radius ** 2

    # CLASS method: operates on class-level state / returns a new instance.
    @classmethod
    def unit_circle(cls):
        return cls(1)

    # STATIC method: pure helper, uses neither self nor cls.
    @staticmethod
    def is_positive(value):
        return value > 0


def explain():
    print("Guideline for choosing the method kind:")
    print("- INSTANCE method: needs the specific object's data (self).")
    print("    e.g. area() depends on this circle's radius.")
    print("- CLASS method: needs the class itself (cls), e.g. alternative")
    print("    constructors or changing shared class state.")
    print("    e.g. unit_circle() builds a Circle using cls.")
    print("- STATIC method: just a related helper with no self/cls needed.")
    print("    e.g. is_positive() is a pure utility.")


if __name__ == "__main__":
    explain()
    print("\nDemo:")
    c = Circle(2)
    print("area()        ->", c.area())                    # instance
    print("unit_circle() ->", Circle.unit_circle().radius)  # class
    print("is_positive() ->", Circle.is_positive(5))        # static
