"""
Question 198 (Easy): Create a static method that adds two numbers.

Solution for Python Logic-Building Question Bank
"""


class Calculator:
    @staticmethod
    def add(a, b):
        # A static method needs no self or cls.
        return a + b


if __name__ == "__main__":
    # Callable on the class...
    print("Calculator.add(2, 3) =", Calculator.add(2, 3))
    # ...or on an instance.
    calc = Calculator()
    print("calc.add(10, 5) =", calc.add(10, 5))
