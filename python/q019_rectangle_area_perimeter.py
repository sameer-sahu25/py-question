"""
Question 19 (Easy)

Question: Calculate the area and perimeter of a rectangle.

Solution for Python Logic-Building Question Bank
"""


def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width


def rectangle_perimeter(length, width):
    """Return the perimeter of a rectangle."""
    return 2 * (length + width)


if __name__ == "__main__":
    length = 10
    width = 5

    area = rectangle_area(length, width)
    perimeter = rectangle_perimeter(length, width)

    print(f"Length    : {length}")
    print(f"Width     : {width}")
    print(f"Area      : {area}")
    print(f"Perimeter : {perimeter}")
