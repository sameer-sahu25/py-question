"""
Question 209 (Medium): Use a setter to reject a negative age or invalid
temperature.

Solution for Python Logic-Building Question Bank
"""


class Person:
    def __init__(self, age):
        self.age = age  # goes through the setter below

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError(f"Invalid age: {value!r} (must be a non-negative int)")
        self._age = value


class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        # Physical sanity check: absolute zero is -273.15 C.
        if value < -273.15:
            raise ValueError(f"Invalid temperature: {value} (below absolute zero)")
        self._celsius = value


if __name__ == "__main__":
    p = Person(30)
    print("age =", p.age)
    try:
        p.age = -5
    except ValueError as err:
        print("Rejected:", err)

    t = Thermometer(20)
    print("celsius =", t.celsius)
    try:
        t.celsius = -300
    except ValueError as err:
        print("Rejected:", err)
