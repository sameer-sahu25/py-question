"""
Question 28 (Medium)

Question: Check whether a year is a leap year.

Solution for Python Logic-Building Question Bank
"""


def is_leap_year(year):
    """Return True if the given year is a leap year, else False.

    A leap year is divisible by 4, except for century years
    which must be divisible by 400.
    """
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


if __name__ == "__main__":
    for year in [2000, 1900, 2024, 2023, 2400]:
        result = "Leap year" if is_leap_year(year) else "Not a leap year"
        print(f"{year} -> {result}")
