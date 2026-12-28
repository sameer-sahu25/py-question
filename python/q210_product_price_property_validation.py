"""
Question 210 (Medium): Create a Product class whose price property validates
values before assignment.

Solution for Python Logic-Building Question Bank
"""


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price  # validated by the setter

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Price must be a number.")
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = float(value)


if __name__ == "__main__":
    p = Product("Book", 12.5)
    print(f"{p.name}: {p.price}")
    p.price = 20   # valid update
    print(f"Updated: {p.price}")
    try:
        p.price = -3
    except ValueError as err:
        print("Rejected:", err)
