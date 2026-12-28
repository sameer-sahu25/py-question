"""
Question 185 (Medium): Create a Vehicle parent class and Car and Bike child
classes with different methods.

Solution for Python Logic-Building Question Bank
"""


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(f"{self.brand} vehicle started.")


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors

    def open_trunk(self):
        print(f"{self.brand} car trunk opened ({self.doors} doors).")


class Bike(Vehicle):
    def __init__(self, brand, gears):
        super().__init__(brand)
        self.gears = gears

    def wheelie(self):
        print(f"{self.brand} bike does a wheelie ({self.gears} gears).")


if __name__ == "__main__":
    car = Car("Toyota", 4)
    bike = Bike("Yamaha", 6)
    car.start()
    car.open_trunk()
    bike.start()
    bike.wheelie()
