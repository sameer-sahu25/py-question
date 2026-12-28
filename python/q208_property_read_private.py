"""
Question 208 (Easy): Create a property to read a private-by-convention
attribute.

Solution for Python Logic-Building Question Bank
"""


class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius  # "private by convention" (single underscore)

    @property
    def celsius(self):
        """Read-only access to the underlying _celsius value."""
        return self._celsius


if __name__ == "__main__":
    t = Temperature(25)
    print("t.celsius =", t.celsius)      # property access (no parentheses)
    print("underlying t._celsius =", t._celsius)
    try:
        t.celsius = 30  # no setter -> raises
    except AttributeError as err:
        print("Cannot assign (read-only property):", err)
