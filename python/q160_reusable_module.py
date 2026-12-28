"""
Question 160 (Medium)
Create a module with reusable functions and verify that importing it does not run the program automatically.
Solution for Python Logic-Building Question Bank

This is the reusable module. Because its runnable code is placed inside the
'if __name__ == "__main__":' guard, importing it from another file will NOT
execute that code (no automatic program run).
"""


def area_of_rectangle(length, width):
    """Return the area of a rectangle."""
    return length * width


def area_of_circle(radius):
    """Return the area of a circle."""
    import math
    return math.pi * radius ** 2


def celsius_to_fahrenheit(celsius):
    """Convert a Celsius temperature to Fahrenheit."""
    return (celsius * 9 / 5) + 32


if __name__ == "__main__":
    # This runs only when the module is executed directly.
    print("[q160_reusable_module] Running as a standalone program.")
    print("area_of_rectangle(4, 5) =", area_of_rectangle(4, 5))
    print("celsius_to_fahrenheit(100) =", celsius_to_fahrenheit(100))
