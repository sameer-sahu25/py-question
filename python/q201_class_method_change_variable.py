"""
Question 201 (Easy): Create a class method that changes a shared class variable.

Solution for Python Logic-Building Question Bank
"""


class Counter:
    total = 0  # shared class variable

    @classmethod
    def reset(cls):
        """Change the shared class variable via cls."""
        cls.total = 0

    @classmethod
    def set_total(cls, value):
        cls.total = value


if __name__ == "__main__":
    Counter.total = 10
    print("Initial total:", Counter.total)
    Counter.set_total(42)
    print("After set_total(42):", Counter.total)
    Counter.reset()
    print("After reset():", Counter.total)
