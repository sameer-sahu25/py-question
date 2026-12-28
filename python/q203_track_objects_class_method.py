"""
Question 203 (Medium): Track the number of objects created using a class method.

Solution for Python Logic-Building Question Bank
"""


class Widget:
    count = 0

    def __init__(self):
        Widget.count += 1

    @classmethod
    def created(cls):
        """Return how many Widget objects have been created so far."""
        return cls.count


if __name__ == "__main__":
    print("Created:", Widget.created())
    w1 = Widget()
    w2 = Widget()
    w3 = Widget()
    print("After creating 3:", Widget.created())
    print("Also via instance:", w1.created())
